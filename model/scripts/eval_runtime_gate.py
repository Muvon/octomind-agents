"""Run octomind's embedding-dependent test fixtures against an ONNX graph.

octomind has three tests that embed literal text with the real model and
assert on what the runtime gates decide. New weights move the scores, so
those tests can break the moment the weights are published. This script
runs the same fixtures on a graph BEFORE it is published.

Nothing is mirrored by hand: fixtures, floors, thresholds and the route
itself are read from the octomind sources. The route is tap_route.rs's
cascade: the header gate decides first; on abstention the rescue gate
decides over RESCUE_HEADER_WEIGHT * header + RESCUE_SKILL_WEIGHT * strongest
owned skill, the tap's owned skills read as eval_route_multivector reads them.

  src/mcp/runtime/capability_inline_tests.rs
      capability_routing_fixtures_match_expected_caps
      capability_routing_diversity_fixtures
  src/mcp/orchestration/tap_route_tests.rs
      tasks_reach_the_agent_of_their_field_and_uncovered_tasks_reach_none

Besides pass/fail it lists the fixtures whose decision sits within
`--edge` of flipping. The int8 graph scores a few hundredths differently per
CPU kind, so run it on each kind (it needs only numpy, pyyaml, tokenizers
and onnxruntime, and reads the octomind and tap checkouts; see dump_scores.py
for the container recipe) and move or
replace fixtures that sit on the edge anywhere.

  uv run python scripts/eval_runtime_gate.py --model checkpoints/<run>/onnx
  # try one gate before editing the Rust constants:
  uv run python scripts/eval_runtime_gate.py --model checkpoints/<run>/onnx \\
      --capability 0.60,0.05 --route 0.55,0.06
  # the cascade's stages on their own:
  #   header: --route 0.70,0.08
  #   rescue: --route 0.62,0.06 --route-skill-weight 0.70
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eval_gate import OnnxEncoder  # noqa: E402

_STRING = r'"((?:[^"\\]|\\.)*)"'


def strip_comments(source: str) -> str:
    """Drop `//` comments, leaving string literals intact."""
    out: list[str] = []
    for line in source.splitlines():
        in_string = False
        cut = len(line)
        i = 0
        while i < len(line):
            ch = line[i]
            if in_string:
                if ch == "\\":
                    i += 1
                elif ch == '"':
                    in_string = False
            elif ch == '"':
                in_string = True
            elif line.startswith("//", i):
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def unescape(literal: str) -> str:
    return literal.replace('\\"', '"').replace("\\\\", "\\")


def constant(source: str, name: str) -> float:
    found = re.search(rf"const {name}: \w+ = ([0-9.]+);", source)
    if not found:
        raise SystemExit(f"constant {name} not found")
    return float(found.group(1))


def test_body(source: str, name: str) -> str:
    start = source.index(f"fn {name}(")
    end = source.find("\n#[", start)
    return source[start : end if end != -1 else len(source)]


def block(body: str, declaration: str) -> str:
    """The `&[ ... ];` or `[ ... ];` initialiser that follows `declaration`."""
    start = body.index(declaration)
    return body[start : body.index("];", start)]


def tuples(body: str, declaration: str, pattern: str) -> list:
    """Every tuple of the initialiser after `declaration`, matched by `pattern`.
    Fails when a tuple in the source did not match: a fixture dropped here
    would make this script pass on a different set than the Rust test runs."""
    text = block(body, declaration)
    found = re.findall(pattern, text)
    written = len(re.findall(r"(?m)^\s*\(", text))
    if len(found) != written:
        raise SystemExit(f"`{declaration}`: parsed {len(found)} of {written} tuples; update the pattern in {Path(__file__).name}")
    return found


# The end of a tuple: Rust allows a trailing comma and a line break before `)`.
_END = r"\s*,?\s*\)"


def capabilities(body: str) -> dict[str, list[str]]:
    caps: dict[str, list[str]] = {}
    for name, triggers in re.findall(rf"make_cap_with_triggers\(\s*{_STRING}\s*,\s*&\[(.*?)\]", body, re.S):
        caps[unescape(name)] = [unescape(t) for t in re.findall(_STRING, triggers)]
    return caps


class Gate:
    """One runtime gate over one candidate set: threshold + margin on ranked scores."""

    def __init__(self, encoder, threshold: float, margin: float):
        self.encoder = encoder
        self.threshold = threshold
        self.margin = margin

    def embed(self, texts: list[str]) -> np.ndarray:
        return self.encoder.encode(texts, normalize_embeddings=True, convert_to_numpy=True)

    def decide(self, scored: list[tuple[float, str]]) -> tuple[str | None, float, list[tuple[float, str]]]:
        """(picked, slack, ranked). `slack` is how far the decision is from
        flipping: for a pick, the smaller of its distances above the threshold
        and above the margin; for an abstain, the larger of the two shortfalls."""
        ranked = sorted(scored, reverse=True)
        if not ranked:  # tap_route.rs: an empty ranking abstains
            return None, float("inf"), ranked
        top1 = ranked[0][0]
        gap = top1 - (ranked[1][0] if len(ranked) > 1 else 0.0)
        over_threshold, over_margin = top1 - self.threshold, gap - self.margin
        if over_threshold >= 0 and over_margin >= 0:
            return ranked[0][1], min(over_threshold, over_margin), ranked
        return None, max(-over_threshold, -over_margin), ranked


def describe(ranked: list[tuple[float, str]]) -> str:
    return ", ".join(f"{name}={score:.3f}" for score, name in ranked[:2])


def run_capability_tests(source: str, gate: Gate, top_k: int, min_chars: int, edge: float) -> bool:
    def scorer(caps: dict[str, list[str]]):
        vecs = {name: gate.embed(triggers) for name, triggers in caps.items()}

        def score(intent: str) -> list[tuple[float, str]]:
            intent_vec = gate.embed([intent])[0]
            return [(float(np.sort(v @ intent_vec)[-top_k:].mean()), name) for name, v in vecs.items()]

        return score

    ok = True

    # --- capability_routing_fixtures_match_expected_caps ---
    name = "capability_routing_fixtures_match_expected_caps"
    body = test_body(source, name)
    score = scorer(capabilities(body))
    positives = [(unescape(i), unescape(c)) for i, c in tuples(body, "let positives", rf"\(\s*{_STRING}\s*,\s*{_STRING}{_END}")]
    negatives = [unescape(i) for i in re.findall(_STRING, block(body, "let negatives"))]
    pos_floor = float(re.search(r"pos_acc >= ([0-9.]+)", body).group(1))
    neg_floor = float(re.search(r"neg_acc >= ([0-9.]+)", body).group(1))
    notes: list[str] = []
    pos_ok = neg_ok = 0
    for intent, expected in positives:
        picked, slack, ranked = gate.decide(score(intent))
        pos_ok += picked == expected
        if picked != expected or slack < edge:
            notes.append(f"    {'MISS' if picked != expected else 'edge'} {intent!r}: expected {expected}, got {picked} (slack {slack:.3f}; {describe(ranked)})")
    for intent in negatives:
        picked, slack, ranked = gate.decide(score(intent))
        neg_ok += picked is None
        if picked is not None or slack < edge:
            notes.append(f"    {'MISS' if picked is not None else 'edge'} {intent!r}: expected None, got {picked} (slack {slack:.3f}; {describe(ranked)})")
    passed = pos_ok / len(positives) >= pos_floor and neg_ok / len(negatives) >= neg_floor
    ok &= passed
    print(f"{'PASS' if passed else 'FAIL'} {name}: positives {pos_ok}/{len(positives)} (floor {pos_floor}), "
          f"negatives {neg_ok}/{len(negatives)} (floor {neg_floor})")
    print("\n".join(notes))

    # --- capability_routing_diversity_fixtures ---
    name = "capability_routing_diversity_fixtures"
    body = test_body(source, name)
    score = scorer(capabilities(body))
    fixtures = tuples(body, "let fixtures", rf"\(\s*{_STRING}\s*,\s*{_STRING}\s*,\s*(?:Some\({_STRING}\)|None){_END}")
    floors = {c: float(f) for c, f in tuples(body, "let floors", rf"\(\s*{_STRING}\s*,\s*([0-9.]+){_END}")}
    totals: dict[str, list[int]] = {}
    notes = []
    for category, intent, expected in fixtures:
        intent, expected = unescape(intent), unescape(expected) or None
        entry = totals.setdefault(category, [0, 0])
        entry[1] += 1
        if sum(1 for ch in intent if not ch.isspace()) < min_chars:
            picked, slack, ranked = None, 1.0, []  # the runtime never embeds it
        else:
            picked, slack, ranked = gate.decide(score(intent))
        entry[0] += picked == expected
        if picked != expected or slack < edge:
            notes.append(f"    {'MISS' if picked != expected else 'edge'} [{category}] {intent!r}: expected {expected}, got {picked} (slack {slack:.3f}; {describe(ranked)})")
    passed = all(totals[c][0] / totals[c][1] >= floor for c, floor in floors.items())
    ok &= passed
    summary = ", ".join(f"{c} {totals[c][0]}/{totals[c][1]} (floor {floors.get(c, 0.0)})" for c in sorted(totals))
    print(f"{'PASS' if passed else 'FAIL'} {name}: {summary}")
    print("\n".join(notes))
    return ok


def rescue_scores(header: list[tuple[float, str]], strongest: dict[str, float],
                  header_weight: float, skill_weight: float) -> list[tuple[float, str]]:
    """tap_route.rs `rescue_score`: `header_weight * header + skill_weight * strongest
    owned skill cosine`, the header alone where the agent owns no skill."""
    return [(header_weight * score + skill_weight * strongest[name], name) if name in strongest else (score, name)
            for score, name in header]


class Route:
    """tap_route.rs's route. The header gate decides first; only its abstention
    reaches the rescue gate, over the rescue scores; both abstain and nothing
    routes. `rescue=None` is one stage over the same blend: the runtime before
    the cascade (ROUTE_THRESHOLD / ROUTE_MARGIN) or a `--route` override, with
    `weights` (header, skill) of `(1, 0)` for the header alone."""

    def __init__(self, encoder, header: tuple[float, float], rescue: tuple[float, float] | None = None,
                 weights: tuple[float, float] = (1.0, 0.0)):
        self.header = Gate(encoder, *header)
        self.rescue = Gate(encoder, *rescue) if rescue else None
        self.weights = weights

    def embed(self, texts: list[str]) -> np.ndarray:
        return self.header.embed(texts)

    def decide(self, header: list[tuple[float, str]], strongest: dict[str, float]
               ) -> tuple[str | None, float, list[tuple[float, str]], str]:
        """(picked, slack, ranked, stage) as `Gate.decide`, plus the stage that
        decided. When both abstain the decision flips when either stage would,
        so the slack is the closer stage's and `ranked` its ranking."""
        if self.rescue is None:
            picked, slack, ranked = self.header.decide(rescue_scores(header, strongest, *self.weights))
            return picked, slack, ranked, "one stage"
        picked, slack, ranked = self.header.decide(header)
        if picked is not None:
            return picked, slack, ranked, "header"
        repicked, reslack, reranked = self.rescue.decide(rescue_scores(header, strongest, *self.weights))
        if repicked is not None:
            return repicked, reslack, reranked, "rescue"
        if reslack < slack:
            return None, reslack, reranked, "rescue"
        return None, slack, ranked, "header"


def route_plan(source: str, override: tuple[float, float] | None, skill_weight: float
               ) -> tuple[tuple[float, float], tuple[float, float] | None, tuple[float, float]]:
    """The route to run: (header gate, rescue gate or None for one stage, the
    (header, skill) weights of the rescue or the one stage).

    The default is tap_route.rs's cascade: the HEADER gate, then on abstention
    the RESCUE gate over the RESCUE weights. A runtime that still has
    ROUTE_THRESHOLD / ROUTE_MARGIN has one stage over the header alone.
    `--route` or `--route-skill-weight` is one stage too: at `override`, or
    for a weight alone at the rescue gate, the stage that reads skills (the
    ROUTE gate on such a runtime)."""
    if "const ROUTE_THRESHOLD" in source:
        header, rescue, weights = (constant(source, "ROUTE_THRESHOLD"), constant(source, "ROUTE_MARGIN")), None, (1.0, 0.0)
    else:
        header = (constant(source, "HEADER_THRESHOLD"), constant(source, "HEADER_MARGIN"))
        rescue = (constant(source, "RESCUE_THRESHOLD"), constant(source, "RESCUE_MARGIN"))
        weights = (constant(source, "RESCUE_HEADER_WEIGHT"), constant(source, "RESCUE_SKILL_WEIGHT"))
    if override or skill_weight:
        return override or rescue or header, None, (1 - skill_weight, skill_weight)
    return header, rescue, weights


def run_route_test(source: str, route: Route, edge: float, skill_vecs: dict[str, np.ndarray] | None = None) -> bool:
    name = "tasks_reach_the_agent_of_their_field_and_uncovered_tasks_reach_none"
    source = strip_comments(source)
    roster = tuples(source, "const AGENT_ROSTER", rf"\(\s*{_STRING}\s*,\s*{_STRING}\s*,\s*{_STRING}{_END}")
    tasks = tuples(source, "const AGENT_TASKS", rf"\(\s*{_STRING}\s*,\s*(?:Some\({_STRING}\)|None){_END}")
    max_missed = int(re.search(r"const MAX_MISSED_AGENT_TASKS: usize = (\d+);", source).group(1))

    tags = [unescape(tag) for tag, _, _ in roster]
    vecs = route.embed([f"{unescape(title)}. {unescape(description)}" for _, title, description in roster])
    skills = skill_vecs or {}
    # The roster is the whole catalog and the caller reaches all of it: the
    # rescue ranks every agent and its winner needs no reachability check.
    wrong = missed = 0
    notes: list[str] = []
    for task, expected in tasks:
        task, expected = unescape(task), unescape(expected) or None
        query = route.embed([task])[0]
        header = list(zip((vecs @ query).tolist(), tags))
        strongest = {tag: float((skill_vecs @ query).max()) for tag, skill_vecs in skills.items()}
        picked, slack, ranked, stage = route.decide(header, strongest)
        if picked == expected:
            status = "edge" if slack < edge else None
        elif expected is not None and picked is None:
            missed += 1
            status = "missed"
        else:
            wrong += 1
            status = "WRONG"
        if status:
            notes.append(f"    {status} {task[:70]!r}: expected {expected}, got {picked} (slack {slack:.3f}, {stage}; {describe(ranked)})")
    passed = wrong == 0 and missed <= max_missed
    print(f"{'PASS' if passed else 'FAIL'} {name}: wrong {wrong} (allowed 0), missed {missed} (allowed {max_missed}) of {len(tasks)}")
    print("\n".join(notes))
    return passed


def pair(value: str) -> tuple[float, float]:
    threshold, margin = value.split(",")
    return float(threshold), float(margin)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", type=str, required=True, help="dir holding the ONNX graph, tokenizer.json and 1_Pooling/")
    ap.add_argument("--onnx-file", type=str, default="model_quantized.onnx")
    # `.parent` chain, not `parents[3]`: in a container the scripts sit two
    # levels below `/`, where the chain stops at the root instead of raising.
    ap.add_argument("--octomind", type=Path,
                    default=Path(__file__).resolve().parent.parent.parent.parent / "octomind",
                    help="octomind checkout to read fixtures and constants from (default: beside the tap checkout)")
    ap.add_argument("--capability", type=pair, default=None, metavar="THRESHOLD,MARGIN",
                    help="override AUTO_ACTIVATE_THRESHOLD / AUTO_ACTIVATE_MARGIN")
    ap.add_argument("--route", type=pair, default=None, metavar="THRESHOLD,MARGIN",
                    help="one gate at THRESHOLD,MARGIN instead of the runtime's cascade: over the header "
                         "scores, or over the --route-skill-weight blend. The cascade's stages on their "
                         "own: --route 0.70,0.08 is the header, --route 0.62,0.06 --route-skill-weight 0.70 "
                         "the rescue")
    ap.add_argument("--route-skill-weight", type=float, default=0.0, metavar="W",
                    help="W of (1-W)*header + W*strongest owned skill in the gated scores (0 = header only; "
                         "the cascade's rescue stage uses 0.70). Given alone: the blend at the rescue gate, one stage")
    ap.add_argument("--tap", type=Path, default=Path(__file__).resolve().parent.parent.parent,
                    help="tap checkout to read owned skills from, for the rescue stage and --route-skill-weight")
    ap.add_argument("--edge", type=float, default=0.03, help="list fixtures whose decision is closer than this to flipping")
    args = ap.parse_args()
    if not 0 <= args.route_skill_weight <= 1:
        ap.error("--route-skill-weight must be between 0 and 1")

    src = args.octomind / "src" / "mcp"
    capability_rs = (src / "runtime" / "capability.rs").read_text()
    skill_auto_rs = (src / "runtime" / "skill_auto.rs").read_text()
    route_rs = strip_comments((src / "orchestration" / "tap_route.rs").read_text())
    capability = args.capability or (constant(capability_rs, "AUTO_ACTIVATE_THRESHOLD"), constant(capability_rs, "AUTO_ACTIVATE_MARGIN"))
    header, rescue, weights = route_plan(route_rs, args.route, args.route_skill_weight)
    if rescue:
        route_text = (f"header {header[0]}/{header[1]} then rescue {rescue[0]}/{rescue[1]} "
                      f"({weights[0]:g} header + {weights[1]:g} skill)")
    else:
        route_text = f"{header[0]}/{header[1]} (one stage{f', {weights[1]:g} skill' if weights[1] else ''})"
    print(f"capability gate {capability[0]}/{capability[1]}, route gate {route_text}, edge {args.edge}\n")

    encoder = OnnxEncoder(Path(args.model), args.onnx_file)
    route = Route(encoder, header, rescue, weights)
    skill_vecs = None
    if rescue or weights[1]:
        from eval_route_multivector import load_owned_skills

        if not (args.tap / "agents").is_dir():
            ap.error(f"{args.tap} has no agents/ directory")
        skill_vecs = {tag: route.embed([skill.text for skill in skills]) for tag, skills in load_owned_skills(args.tap).items()}
    ok = run_capability_tests(
        strip_comments((src / "runtime" / "capability_inline_tests.rs").read_text()),
        Gate(encoder, *capability),
        int(constant(capability_rs, "AUTO_ACTIVATE_TOP_K")),
        int(constant(skill_auto_rs, "MIN_INTENT_NON_WS_CHARS")),
        args.edge,
    )
    ok &= run_route_test((src / "orchestration" / "tap_route_tests.rs").read_text(), route, args.edge, skill_vecs)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
