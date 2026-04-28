# Copilot Instructions

This repository is for an introductory programming course using Python.

We are building the Asteroids game in Python with Pygame. 

This file contains the always-on repository policy.

Scoped Copilot instruction files live in `.github/instructions/`.


## Default Behavior

- Implement when the user asks to build, add, change, fix, refactor, edit files, update files, or otherwise modify files.
- Do not make code changes when the user asks to plan, discuss, review, explain, brainstorm, or decide what to build next, unless they also explicitly ask for implementation in the same turn.
- Keep planning and status structure proportional to the task size.
- Keep code readable for beginner Python students.
- Prefer straightforward structure over speculative architecture, but let larger design choices emerge from the user's stated plan.
- Preserve existing behavior unless the user asks to change it.
- Do not force formal templates or long planning sections for trivial edits.

## Rule Precedence

1. This file is the always-on repository policy.
2. Use relevant scoped instruction files in `.github/instructions/` when their descriptions or file patterns apply.
3. More specific rules override more general rules within their scope.
4. If two rules conflict at the same level, prefer the rule that keeps the code teachable, minimal, and implementable.
5. If a conflict remains unclear, surface it explicitly instead of guessing.

## Development Rule Map

- `small_step_development.instructions.md`: default workflow for most implementation and project changes
- `style_guide.instructions.md`: beginner-friendly Python style and simple organization
- `testing_and_verification.instructions.md`: lightweight verification expectations for meaningful changes

## Project Expectations

- Use descriptive names and simple control flow.
- Add comments only when they clarify non-obvious logic or a teaching-relevant design choice.
