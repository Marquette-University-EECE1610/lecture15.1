---
description: "Use when the user asks to implement a code or project change; keep the work small, runnable, observable, and verifiable."
applyTo: "**/*"
---

# Development Rule: Small Step Development

## When It Applies

Use this when the user asks for a code or project change, not for planning-only, review-only, explanation, or brainstorming requests.

## Purpose

Build the game one small working step at a time. Each step should add or fix one clear capability that the user can run, observe, or verify while keeping the program understandable.

## Default Process

For non-trivial changes, briefly state only what helps the user keep their place:

1. The goal of the step
2. What the user will be able to run, observe, or verify after the step
3. What remains for a later planning decision

For very small changes, keep this brief rather than turning it into ceremony.

## Rules

- Prefer the smallest useful increment over large multi-feature changes.
- Keep the program runnable after each meaningful step.
- Prefer steps that produce visible progress for the user when the task has visible behavior.
- Prefer a simple working version before adding complexity or polish.
- Do not add unrelated features while implementing the current step.
- Avoid introducing extra architecture before the user's stated plan calls for it.
- If structural work is needed, keep it small and tied to the current stated goal.
- If a step becomes too large to explain clearly, break it into smaller steps.

## What Counts As Done

A step is done when:

- the requested behavior is implemented or fixed
- the program still runs
- the user can run the program and observe the new step or fix, or understand the quick check for non-visual work
- existing behavior still works unless intentionally changed
- the change has a quick check
- no unrelated features were added
