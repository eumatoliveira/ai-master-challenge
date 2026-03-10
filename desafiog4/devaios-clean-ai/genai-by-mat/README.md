# DevAIOS

## Why this folder should exist

This folder is a local AI-workspace, not an application runtime dependency.

It should exist because it gives the developer a stable place to keep:

- reusable prompts
- architecture notes
- process-log evidence
- workflow templates
- local skills or operating playbooks for AI-assisted development

## Why that matters

For challenges like the G4 AI Master process, the final code is only part of the evaluation. The candidate also needs to show:

- how the problem was decomposed
- what prompts or instructions were used
- where AI was helpful
- where AI was wrong and had to be corrected
- what human judgment changed the final solution

Keeping a folder like `C:\\Users\\mathe\\Skills\\DevAIOS` makes that workflow reproducible and easier to maintain across projects.

## What this folder is not

- It is **not** required for the Lead Scorer app to run.
- It is **not** a production dependency.
- It is **not** part of the public dataset contract.

The app in `submissions/matheus-souza/solution` runs independently from this folder.

## Recommended contents

- `prompts/` for reusable master prompts
- `architectures/` for system blueprints
- `process-logs/` for narrative evidence and screenshots
- `templates/` for README, PR and submission structures
- `checks/` for repeatable validation checklists

## Suggested rule

Use this folder for **AI workflow assets** and keep the actual deliverable inside the challenge submission folder.

