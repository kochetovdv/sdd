# SDD — Spec-driven development

English · [Русский](README.ru.md)

Turn a feature request into a specification with clear acceptance criteria. Use SDD to plan the work, implement the change, and independently review it against those criteria. You can also start with an existing codebase and audit its API, architecture, performance, security, or data quality.

## Getting started

Start with the [orchestrator](sdd-orchestrator/SKILL.md) for a feature or the [audit skill](audit/SKILL.md) for an investigation. Each skill lives in its own directory. To install individual skills, copy or link the directories into the skills root recognized by your agent, for example `.agents/skills/` or `~/.cursor/skills/`. Keep the whole audit directory together so links to its checklists resolve. The skill instructions and audit templates are written in Russian.

## Skills

| Task | Skill |
| --- | --- |
| Route work and review handoffs | [Orchestrator](sdd-orchestrator/SKILL.md) |
| Define scope, scenarios and acceptance criteria | [Requirements analyst](sdd-requirements-analyst/SKILL.md) |
| Design boundaries, data flows and contracts | [Solution architect](sdd-solution-architect/SKILL.md) |
| Break work into tasks and dependencies | [Task planner](sdd-task-planner/SKILL.md) |
| Test a hypothesis against a baseline | [R&D investigator](sdd-rnd-investigator/SKILL.md) |
| Implement and test a change against a contract | [Contract-first delivery](contract-first-delivery/SKILL.md) |
| Review implementation independently | [Acceptance reviewer](spec-acceptance-reviewer/SKILL.md) |
| Simplify verified code | [Craft](sdd-craft/SKILL.md) |
| Recheck end-to-end behavior and repository state | [Discipline](sdd-discipline/SKILL.md) |
| Coordinate work across features and repositories | [Scale](sdd-scale/SKILL.md) |
| Investigate an existing system | [Audit](audit/SKILL.md) and [shared audit procedure](audit/core.md) |

Use specifications and code as the source of truth. Support material findings with evidence. Keep implementation and acceptance review independent. Production audits are read-only. Keep project-specific information and secrets in the project where they belong.

## Example request

“Review this pull request against its specification. For each acceptance criterion, show the evidence that it is met and identify what still needs testing.”

SDD is free. [Support](https://github.com/kochetovdv/sdd/issues) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [MIT license](LICENSE)

Build the bilingual plugin ZIP from a checkout with `python plugin/build.py`.
