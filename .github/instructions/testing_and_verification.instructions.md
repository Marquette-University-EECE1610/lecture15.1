---
description: "Use after implementing a code or project change; give a quick check appropriate for beginner starter code."
applyTo: "**/*"
---

# Development Rule: Testing and Verification

## When It Applies

Use this after implementing a code or project change. For planning-only, review-only, explanation, or brainstorming requests, do not add verification steps unless they help answer the request.

## Purpose

Changes should be checked in a lightweight way that fits a beginner Python game project.

## Baseline Expectations

For code changes, give a quick check the user can understand.

For visible gameplay changes, say what to run and what should be seen.

For non-visual changes, say what was inspected or why no runtime check was needed.

## Choose The Right Verification

- Use automated tests or simple assertions only when they make the idea clearer.
- Prefer a short manual check for graphics, animation, timing, or input behavior.
- If a runtime check is not practical, say so briefly.
- Most small teaching-sized changes do not require a new automated test file.

## Manual Verification

When a manual check is useful, describe the steps a human should follow and what they should observe. For example:

```bash
python main.py
```

Then explain what the user should observe in the running game.

## Scope Control

- Do not add heavy test scaffolding that outweighs the value of the change.
- For beginner-facing code, clarity of the check matters more than test volume.
- Prefer the lightest check that still gives confidence.
