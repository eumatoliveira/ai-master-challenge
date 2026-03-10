---
name: staff-engineer-brain
description: Staff-engineering skill for software design, AI-assisted code review, stack study, TDD implementation, production readiness checks, and generation of PRD, architecture, test plan, and runbook artifacts. Use when the task requires structured engineering workflows, reusable templates, or reference material from DevAIOS without relying on the staff-ai-cli.
---

# Staff Engineer Brain

Use this skill as the default operating guide for engineering work inside `DevAIOS/.agents`.

## Follow This Order

1. Read the user request and classify it as one of: design, implementation, review, production review, stack study, or bug fix.
2. Load only the minimum relevant files from this skill.
3. Produce concrete artifacts, code changes, or review findings. Do not stop at generic advice.

## Use These Workflows

- For project kickoff, read `.agents/workflows/new-project.md`.
- For feature delivery with tests first, read `.agents/workflows/tdd-implement.md`.
- For stack discovery before coding, read `.agents/workflows/study-stack.md`.
- For release hardening, read `.agents/workflows/production-review.md`.
- For AI-generated code review, read `.agents/workflows/code-review-ia.md`.
- For bug fixing, read `.agents/workflows/fix-mode.md`.

## Use These Templates

- PRD: `templates/prd-template.md`
- Architecture: `templates/architecture-template.md`
- Test plan: `templates/testplan-template.md`
- Runbook: `templates/runbook-template.md`

## Load References Only When Needed

- Review patterns and MCP guidance: `resources/ai-code-review-patterns.md`
- Prompt-writing guidance: `resources/prompt-engineering.md`
- Token budget guidance: `resources/token-estimation.md`
- Ontology/schema support: `resources/ontology-schema.json`
- AI tools and platform references: `resources/ai-tools-docs-index.md`, `resources/ai-local-cloud-docs.md`, `resources/integrations-docs-index.md`, `resources/antigravity-openai-knowledge.md`

## Execution Rules

- Prefer evidence over assumptions. Verify library, API, and framework behavior against official docs when the task depends on current behavior.
- Keep outputs traceable to business rules, constraints, and risks.
- Call out blockers first in reviews, then should-fix items, then cosmetic issues.
- Reuse the bundled templates instead of inventing new document structures.
- Keep context lean. Do not bulk-load every resource file.
