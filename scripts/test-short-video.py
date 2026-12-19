"""Exercise short-video routing against representative step outputs."""

from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parent.parent
with (ROOT / "workflows/short-video.toml").open("rb") as stream:
    WORKFLOW = tomllib.load(stream)
STEPS = {step["name"]: step for step in WORKFLOW["steps"]}

SCRIPT = "HOOK: 3\nSCRIPT-PASS"
REVIEW = "REVIEW-PASS"
BASE = "./video-out/demo"
VOICE = f"VOICE-READY\nBeat 1 | {BASE}/vo/1.wav | 1.9s | {BASE}/vo/1.json"
VISUALS = f"VISUALS-READY\nBeat 1 | {BASE}/1.html | {BASE}/1.mp4 | 1080x1920 | 30 fps | 2s | none"
ASSEMBLY = f"ASSEMBLY-READY\nMaster: {BASE}/cuts/master.mp4\nBeat 1 | source 0–2s, cut 0–2s; no caption fixes"
FINISH = f"REVIEW-READY\nMaster: {BASE}/cuts/master.mp4\nReview: {BASE}/review/"
BLOCKED = "RENDER-BLOCKED: beat 1 is missing its required artifact; export it."
SUCCESS = {
    "judge": SCRIPT, "voice": "No narration.", "visuals": VISUALS,
    "assemble": ASSEMBLY, "finish": FINISH, "review": REVIEW,
}


def matches(condition: dict, outputs: dict[str, str], default: str) -> bool:
    output = outputs.get(condition.get("output", default), "")
    return re.search(condition["matches"], output) is not None


def route(**overrides: str) -> list[str]:
    """Walk first-match graph edges using the outputs of the final loop rounds."""
    outputs = SUCCESS | overrides
    node = WORKFLOW["entry"]
    visited = []
    for _ in range(WORKFLOW["max_transitions"]):
        visited.append(node)
        step = STEPS[node]
        if step.get("conditional"):
            branch = "on_match" if matches(step["condition"], outputs, node) else "on_no_match"
            visited.extend(step.get(branch, []))
        node = next(
            edge["to"] for edge in WORKFLOW["edges"]
            if edge["from"] == node and ("when" not in edge or matches(edge["when"], outputs, node))
        )
        if node == "$end":
            return visited
    raise AssertionError(f"route exceeded transition limit: {visited}")


class ShortVideoTest(unittest.TestCase):
    def test_portable_regexes(self) -> None:
        for owner in [*WORKFLOW["steps"], *WORKFLOW["edges"]]:
            for key in ("when", "exit_when", "condition"):
                if key in owner:
                    with self.subTest(condition=owner[key]):
                        re.compile(owner[key]["matches"])

    def test_valid_routes(self) -> None:
        voiced = VOICE + f"\nBeat 2 | {BASE}/vo/second take.wav | 3.7s | {BASE}/vo/2.json"
        motion = VISUALS + f"\nBeat 2 | {BASE}/2.html | {BASE}/2.mp4 | 1080x1920 | 30 fps | 4s | none"
        for variant in range(1, 6):
            for voice, visuals in ((voiced, motion), ("No narration.", "No motion beats.")):
                with self.subTest(variant=variant, voice=voice, visuals=visuals):
                    judge = f"HOOK: {variant}\r\nSCRIPT-PASS\r\n"
                    trace = route(judge=judge, voice=voice, visuals=visuals, review="REVIEW-PASS\n")
                    self.assertEqual(trace[-2:], ["disclosures", "package"])

    def test_script_exhaustion_is_not_approval(self) -> None:
        for judge in ("", "SCRIPT-PASS", "HOOK: 0\nSCRIPT-PASS", "HOOK: 6\nSCRIPT-PASS",
                      "HOOK: 13\nSCRIPT-PASS", "HOOK: three\nSCRIPT-PASS", "HOOK: 3 SCRIPT-PASS",
                      "HOOK: 3\nSCRIPT-FAIL", f"Unsupported fact. Fix it.\n{SCRIPT}",
                      f"{SCRIPT}\nSCRIPT-FAIL", f"~~~\n{SCRIPT}\n~~~"):
            with self.subTest(judge=judge):
                self.assertFalse(matches(STEPS["script"]["exit_when"], {"judge": judge}, "script"))
                self.assertEqual(route(judge=judge), ["script", "script-hold"])
        self.assertTrue(matches(STEPS["script"]["exit_when"], {"judge": SCRIPT}, "script"))
        self.assertEqual(STEPS["script"]["max_iterations"], 3)

    def test_review_exhaustion_is_not_approval(self) -> None:
        for review in ("", "Beat 1 needs a fix.\nREVIEW-FAIL", "Beat 1 needs a fix.\nREVIEW-PASS",
                       "REVIEW-FAIL\nREVIEW-PASS", "REVIEW-PASS\nREVIEW-FAIL", "~~~\nREVIEW-PASS\n~~~"):
            with self.subTest(review=review):
                self.assertFalse(matches(STEPS["polish"]["exit_when"], {"review": review}, "polish"))
                self.assertEqual(route(review=review)[-1], "review-hold")
                self.assertNotIn("disclosures", route(review=review))
        for review in (REVIEW, BLOCKED):
            self.assertTrue(matches(STEPS["polish"]["exit_when"], {"review": review}, "polish"))
        self.assertEqual(STEPS["polish"]["max_iterations"], 3)

    def test_missing_or_blocked_render_artifacts_do_not_advance(self) -> None:
        cases = {
            "voice": ("VOICE-READY", VOICE.rsplit(" | ", 1)[0], VOICE.replace(f"{BASE}/vo/1.wav", "")),
            "visuals": ("VISUALS-READY", VISUALS.replace(f"{BASE}/1.mp4", ""),
                        VISUALS.replace(f"{BASE}/1.html", ""), "No motion beats.\nBeat 1 is missing."),
            "assemble": ("ASSEMBLY-READY", ASSEMBLY.replace(f"{BASE}/cuts/master.mp4", ""),
                         ASSEMBLY.rsplit("\n", 1)[0]),
        }
        for step, malformed in cases.items():
            for output in ("", BLOCKED, SUCCESS[step] + "\n" + BLOCKED, *malformed):
                with self.subTest(step=step, output=output):
                    self.assertEqual(route(**{step: output})[-1], step)
        for finish in ("", BLOCKED, "REVIEW-READY", FINISH.rsplit("\n", 1)[0],
                       FINISH.replace(f"{BASE}/cuts/master.mp4", ""), FINISH + "\n" + BLOCKED):
            for review in (BLOCKED, REVIEW):
                with self.subTest(finish=finish, review=review):
                    trace = route(finish=finish, review=review)
                    self.assertEqual(trace[-1], "review-hold")
                    self.assertNotIn("disclosures", trace)


if __name__ == "__main__":
    unittest.main()
