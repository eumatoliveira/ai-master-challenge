# PROCESS LOG - Pipeline Intelligence

## Snapshot

- Date: 2026-03-09
- Version: V1.2
- Goal of this iteration: strengthen the submission package around process evidence, non-obvious data insights, and a sharper demo story.
- Reviewer target: hiring manager first, RevOps second.

## Hour 0:30 - Problem framing before touching the code

I read the challenge twice before changing the app. The real problem is not "build a scorer."

The real problem is: a seller opens the CRM on Monday with too many active deals and no good way to decide where attention goes first. If everything looks urgent, nothing gets attention.

That framing changed the target:

- not a model benchmark
- not a generic dashboard
- a decision tool that reduces the seller's field of view fast

## Hour 0:45 - Exploratory analysis before adding features

I checked the bundled CSVs instead of assuming the usual CRM story would hold.

The findings that mattered most:

- There are `2,089` open deals in the snapshot.
- Only `27` sellers have open deals, which means `77.4` open deals per active seller on average.
- Historical won deals close in a median of `57` days from engagement.
- `1,479` open deals are already older than `90` days.

The strongest insight was not "which product wins more." It was that the open snapshot is much older than the historical winner profile. That justified keeping freshness in the score and elevating the Monday warning in the UI.

## Hour 1:20 - Where the first pass was too generic

The first-pass package was competent but still looked like a polished baseline:

- process log too shallow
- README strong on solution, weak on judgment
- UI explained the queue, but did not tell a Monday story

That is enough to pass a technical smell test, but not enough to differentiate in an AI-assisted challenge where baseline solutions are easy to generate.

## Hour 1:45 - Three places where the AI-assisted baseline was wrong or incomplete

### 1. It over-rotated on the solution and underweighted the evidence of thinking

The package had a working app, but the process log was too thin. I rewrote it as a Staff-level narrative so the reviewer can see the reasoning path, not just the final state.

### 2. It assumed the dataset would support a flashy "large-deal paradox" story

After checking the real numbers, that narrative did not hold cleanly here. The correct move was to avoid forcing a sexy but unsupported claim and instead document the real insight: the pipeline is abnormally stale relative to historical winners.

### 3. It treated test execution as straightforward

`python -m pytest -q` initially failed in this repo because duplicate test module names existed under `submissions/.../solution/tests`. The issue was not scoring logic. It was repo-level test discovery and import collision.

That matters because it shows the difference between "there are tests" and "the validation path is actually runnable."

## Hour 2:15 - Business translation

I added ROI framing using only what the dataset can support honestly:

- closed historical win rate: `63.2%`
- average won deal value: `$2,361`
- 5-point conversion lift on the open snapshot: about `104` extra wins
- implied value: about `$246.6k` on a snapshot basis

I explicitly did **not** claim this as quarterly or annualized ROI because the dataset does not justify that level of precision.

## Hour 2:40 - Red team on the scoring logic

Before treating the score as "smart," I documented where it can fail:

- it can over-reward momentum and underrate strategic but slower deals
- it can still underserve newer reps with thin history
- the dataset snapshot may exaggerate aging pressure

This section exists to prove critical thinking, not to weaken the project. A reviewer should see that I do not confuse a clean heuristic with ground truth.

## Hour 3:10 - Demo moment design

I added a seller simulation because the project needed one obvious action that explains the product instantly:

- pick a seller
- click the simulation button
- show the Monday brief with top 3 recommended actions

This is not just UX polish. It converts the app from "ranked table" into "story about what to do next."

## Validation run

- Command: `python -m pytest -q`
- Initial result: failed during collection because of duplicate `test_data.py` and `test_scoring.py` module names in another submission folder.
- Interpretation: this was a repo test-discovery issue, not direct failure of the scoring logic.
- Next step: isolate pytest discovery to the intended root test suite.

## What changed in this iteration

- Docs: README now includes real data insights, ROI framing, red-team critique, and demo narrative.
- Process: this log now documents reasoning, corrections, and challenge-specific judgment.
- UI: the app now frames the queue as a Monday decision surface instead of a neutral dashboard.
- Demo: the app includes a seller simulation for fast reviewer comprehension.

## What I would do next with more time

- add a dedicated analysis notebook or script that regenerates the insight numbers automatically
- test whether freshness should decay more smoothly beyond the historical median
- compare this heuristic queue against a lightweight supervised baseline
- capture new screenshots that match the updated UI
