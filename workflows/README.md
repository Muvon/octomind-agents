# Workflows

Public, multi-step workflows fetched by name with `octomind workflow <name>`.

Each takes a single stdin input and drives it to a **validated** result — most
chain a gate, an evaluator-optimizer loop, or an independent verifier so the
output is checked against a machine-readable verdict, not just generated.

Each file here is one workflow: `workflows/<name>.toml`. The file stem is the
invocable name — `plan-and-build.toml` → `octomind workflow plan-and-build`.

## Available workflows

Build / repo (operate on the current directory):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`develop`](./develop.toml) | Implements an existing feature spec: gathers context, then iterates a developer/evaluator loop whose independent evaluator re-runs the build/test gate, proves every requirement's test fails on the old code and passes on the new, and rejects tampered tests until it approves, then summarizes the change. | `loop` + `conditional` |
| [`debug`](./debug.toml) | Reproduces a bug and locates its root cause in the current repo, iterates a fix/verify loop until a test proves it fixed, then summarizes the change. | `loop` + `conditional` |
| [`upgrade`](./upgrade.toml) | Upgrades dependencies (named packages, or safe patch/minor by default), fixes breakages in a bump/verify loop until the project's checks pass, then writes upgrade notes. | `loop` + `conditional` |
| [`harden`](./harden.toml) | Security-audits the current repo across OWASP lenses, then fixes and independently re-audits in a loop until findings are resolved and checks stay green. | `loop` + `conditional` |
| [`learn`](./learn.toml) | Grounds project memory from the codebase, promotes durable knowledge into the .box/ knowledge base, then audits and fixes the notes until every claim verifies against the repo. | `loop` + `conditional` |
| [`review`](./review.toml) | Reviews the current unstaged changes against the request, independently verifies each finding, then branches on a deterministic verdict to an approval note or a prioritized fix list. | `conditional` |
| [`deep-review`](./deep-review.toml) | Reviews a change from five independent lenses in parallel, adversarially verifies every finding against the real code, then synthesizes one severity-ordered review with a verdict. | `parallel` |
| [`document`](./document.toml) | Verifies the current changes and drafts a consistent README update, changelog, and release notes from one shared classification. | Single step with skills |
| [`plan-and-build`](./plan-and-build.toml) | Turns a feature request into an EARS behavioral spec with testable requirements, stops with clarifying questions when anything is unresolved, then implements it in a developer/evaluator loop whose independent evaluator re-runs the checks, proves every requirement's test fails on the old code and passes on the new, and rejects tampered tests before summarizing the change. | graph + `loop` |
| [`triage`](./triage.toml) | Checks an issue report against the current repo, verifies every code anchor, then produces a CONFIRMED / NEEDS_INFO / NOT_A_BUG verdict with labels, priority, and a maintainer reply draft; never posts. | `conditional` |
| [`test`](./test.toml) | Writes behavior tests for the changed code or a named module, then proves they catch bugs by passing on current code, touching only test files, and failing under deliberate mutations that are reverted exactly. | `loop` |
| [`postmortem`](./postmortem.toml) | Builds a timestamped timeline from pasted incident evidence, analyzes contributing factors and response metrics in parallel, writes a blameless postmortem, and loops an independent judge until it is traceable, blameless, and arithmetically correct. | `parallel` + `loop` |

Build / market / write / research (driven by a single stdin goal):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`scout`](./scout.toml) | Mines a field for evidenced pain via parallel community, review, and demand sweeps, vets candidates adversarially into ranked briefs or an honest no-signal verdict. Chain the winner into launch. | `parallel` + `loop` + `conditional` |
| [`launch`](./launch.toml) | Takes a product idea from market exploration to an honest go/no-go, then, only if viable, produces a GTM strategy, brand, pitch, ads, and a zero-budget launch plan. | `conditional` |
| [`content`](./content.toml) | Turns a brief into a researched, publish-ready article in the current directory, refined by an edit/audit loop until it passes. Chain the promote workflow for social adaptation. | `loop` |
| [`promote`](./promote.toml) | Turns an existing article into grounded, platform-native social drafts for each network requested, polished by a fix/audit loop until all pass, then delivered to files or inline. Chain after content. | `loop` |
| [`demo-video`](./demo-video.toml) | Turns a product brief into a captioned demo video made in a browser: a scripted recording of the live web app, HTML motion graphics for titles and stats, one cut, then a read-only reviewer checks exported frames in a fix/review loop. Nothing is uploaded. | `loop` |
| [`short-video`](./short-video.toml) | Turns a topic, notes or a source into a faceless vertical short for Shorts, TikTok or Reels. A read-only script pass gates production; optional narration gives HTML motion graphics real audio timings. A second read-only pass checks exported frames, originality, and final caption holds and sync before packaging the cover, post copy and publish checklist. A blocked render or unpassed review ends with findings instead. Nothing is uploaded. | `graph` + `loop` |
| [`research`](./research.toml) | Investigates a question from background, evidence, and counter-argument angles in parallel, synthesizes a cited report, then loops a groundedness judge until every claim verifies against its sources. | `parallel` + `loop` |
| [`localize`](./localize.toml) | Transcreates content into every requested language, working each one in its destination file in-place (or inline when none is given), loops fix and audit until each passes native-fluency review, then ends with a per-language summary. | `loop` |
| [`apply`](./apply.toml) | Turns a master resume and a job posting into a tailored, ATS-optimized resume, a cover letter, and an honest match-gap report, refined by a screen/fix loop. Produces documents; never auto-submits. | `loop` |
| [`report`](./report.toml) | Turns a data source into a decision-ready report with every number computed from the data and inline-SVG charts, refined by an accuracy loop, delivered as self-contained HTML that prints to PDF. | `loop` |
| [`seo`](./seo.toml) | Audits a site or page across technical, on-page, off-page, and GEO lenses, then turns the evidence-bound findings into a tiered, finding-traceable, KPI-tagged SEO strategy brief. | sequential |
| [`ai-visibility`](./ai-visibility.toml) | Checks how AI engines answer a fixed set of buyer questions, compares the result with the last run, ranks the cited sources worth working on, and drafts disclosed replies and editor pitches for review. Never posts or sends. | graph + `parallel` + `loop` |
| [`outreach`](./outreach.toml) | Builds a cold email sequence from live target research, then reviews drafts for sourced claims, brevity, one soft ask, and compliance flags in a bounded critique loop. Delivers follow-up email drafts with any unresolved findings. Never sends. | `loop` |

Everyday life (paste or point at the thing; get a checked document back — you act, nothing is sent or submitted for you):

| Name | What it does | Showcases |
|------|--------------|-----------|
| [`decode`](./decode.toml) | Routes a confusing letter, bill, contract, lease, or notice to the matching agent, composes a plain-language decode with red flags, deadlines, next steps, and a draft reply when warranted, and verifies every figure and date against the source. | `conditional` + `loop` |
| [`health-brief`](./health-brief.toml) | Extracts structured health facts and gates on red flags first, then analyzes labs, medications, and symptom context in parallel and delivers a judge-checked, non-diagnostic visit-prep brief with ranked questions for your clinician. | graph + `parallel` + `loop` |
| [`money-checkup`](./money-checkup.toml) | Turns a bank or card statement export into a subscription and fee audit with every figure computed from the transactions, independently recomputed by an auditor loop, and ranked by annualized savings. | `loop` |
| [`meeting`](./meeting.toml) | Turns a meeting transcript or notes into minutes, decisions, owner-and-date action items, and follow-up drafts, each traced to a verbatim quote by an independent verifier loop. | `loop` |
| [`meal-plan`](./meal-plan.toml) | Turns household constraints into a 7-day meal plan with recipes, aisle-grouped grocery list, and prep schedule, then loops an independent auditor on allergens, list coverage, daily time, and budget until it passes. | `loop` |
| [`trip`](./trip.toml) | Turns a trip request into a day-by-day itinerary and budget table via parallel logistics, lodging, and activities research, then loops a feasibility audit on pacing, transit, opening hours, and budget. | `parallel` + `loop` |
| [`fixit`](./fixit.toml) | Triages a broken thing at home, in the car, or with a pet; stops immediately on danger signs, otherwise routes to the matching agent for a ranked diagnosis, DIY-vs-pro call, and fix plan checked by a safety auditor. | graph + `loop` |
| [`interview-prep`](./interview-prep.toml) | Turns a master resume and a job posting into a grounded interview prep pack — likely questions, STAR stories from real experience, honest gap answers — refined by a screen/fix loop. Chain after apply. | `loop` |

## How resolution works

`octomind workflow <arg>` resolves like `octomind run <name>`:

- `octomind workflow plan-and-build` — **bare name** → fetched from taps
  (`<tap>/workflows/plan-and-build.toml`), first tap wins (user taps first,
  built-in `muvon/tap` last).
- `octomind workflow ./my.toml` — **existing path / `*.toml`** → loaded as a
  local file, no role restriction.
- `octomind workflow` — **no argument** → lists every workflow available across
  your taps.

Workflows read their driving input from stdin and stream per-step progress to
stderr:

```sh
echo "Add a --json flag to the export command" | octomind workflow plan-and-build
octomind workflow plan-and-build --dry-run   # validate + print the plan, run nothing
```

## Public agents only

Workflows fetched from a tap are validated to use **tap agents only** —
every step's `role` must be the tag of an agent installed via taps
(e.g. `developer`, `writer`, `assistant`). A namespace is a directory
`agents/<ns>/`, and its base agent has the tag `<ns>`. This tap has no variants,
so its workflows name base agents; a variant would be `<ns>:<variant>` and
belongs in a private tap (see `ARCHITECTURE.md`, "Namespaces, base agents,
variants, and skills"). Declare required step skills in `skills = [...]` for
Octomind to preload; naming a skill in prompt prose does not preload it.
State the task, decisions, and output contract in the prompt instead of
repeating the preload list.

Use the skill's bare name from `agents/<ns>/skills/`. A tap skill can be
preloaded only by a step whose `role` belongs to its owner namespace. To get
work from another field, put it in a step run by that specialist and pass the
result forward. Local workflow files may use local config roles; project and
user skills are separate from the tap skill catalog.

## Structure

```toml
# Title: My Workflow                 # optional comment — human title for web/SEO rendering
name = "my-workflow"                 # required, matches the file stem
description = "What it does."        # shown in `octomind workflow` listing and on the website

[[steps]]                            # one or more steps, run top to bottom
name = "plan"                        # unique step name (also a {{var}} for later steps)
role = "developer"                   # public tap agent name
skills = ["spec-authoring"]           # optional; skills to preload for this step
prompt = "Plan this: {{input}}"      # {{input}} = stdin; {{step-name}} = a prior step's output
# session = "fresh" | "continue"     # optional; reuse one session across iterations
# timeout = 0                        # optional, seconds (0 = none)
# retries = 0                        # optional
# readonly = true                    # optional; the step's agent starts with --readonly (read-only tools only: no shell, no file writes, cannot delegate). Default false
# model = "openrouter:..."           # optional per-step model override
# workdir = "./sub/project"          # optional working directory
```

### Step kinds

A step is **sequential** by default. Set exactly one flag to change its kind:

- `parallel = true` — run its `[[steps.run]]` sub-steps concurrently (≥2 required).
- `loop = true` — repeat `run` sub-steps until `exit_when` matches (`max_iterations`, default 10).
- `conditional = true` — run `on_match` / `on_no_match` sub-steps based on a `condition`.

### Graph routing

Steps run top to bottom by default. For explicit control flow — conditional
branches and bounded cycles (e.g. a review→fix loop) — declare `entry`,
`max_transitions`, and top-level `[[edges]]`. Every step kind above becomes a
graph node; `$end` is the reserved terminal target.

- `entry` — name of the first node to run.
- `max_transitions` — hard cap on total node executions; bounds cycles.
- `[[edges]]` — `from`/`to` routes, tested in declaration order. Add
  `when = { contains = "..." }` or `when = { matches = "regex" }` for a
  conditional route; each node needs exactly one unconditional default edge,
  declared last.

In graph mode an output is readable only if its producer ran on the selected
route. Octomind fails the step at runtime (not in `--dry-run`) when a prompt reads
`{{x}}` and `x` was skipped, so a node reached by several routes must not read a
route-specific output — give each route its own tail node, or use ordered
`conditional` blocks (skipped sub-steps resolve to empty text). `lint-workflows.sh`
checks this.

### Variable substitution

- `{{input}}` — the stdin passed to the workflow.
- `{{<step-name>}}` — the assistant output of an earlier step.
- Standard placeholders (`{{DATE}}`, `{{CWD}}`, `{{GIT_STATUS}}`, …) and
  `<context>path</context>` blocks are expanded per step, same as a chat session.

See [`plan-and-build.toml`](./plan-and-build.toml) for a complete example.
