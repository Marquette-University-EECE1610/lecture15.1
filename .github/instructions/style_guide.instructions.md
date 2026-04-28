---
description: "Use when editing Python code in this beginner-friendly Pygame Asteroids project; covers readable style and simple organization without preselecting an architecture."
applyTo: "**/*.py"
---

# Development Rule: Project Style Guide

## Purpose

Keep the codebase clear, teachable, and well-suited to an introductory Python game project.

## Core Style Principles

### 1. Prefer Beginner-Readable Code

Use names, control flow, and structure that students can follow without advanced Python knowledge.

- Prefer explicit code over clever shortcuts.
- Keep functions and methods focused on one job.
- Avoid dense one-liners when a few clear lines are easier to read.

### 2. Keep Structure Simple

Use straightforward modules, functions, and classes.

- Avoid deep inheritance trees.
- Avoid framework-like abstractions for a small game.
- Introduce new layers only when the current user plan needs them.

### 3. Keep State Understandable

Prefer explicit, easy-to-find state over hidden global behavior.

- Make important game variables easy to find.
- Keep mutation localized to update logic.
- Avoid duplicated derived state unless it serves a clear purpose.

### 4. Use Clear Interfaces

Choose function and method signatures that make the data flow obvious.

- Pass needed values directly instead of depending on unrelated globals.
- Return results that are easy to inspect and test.
- Use small helper functions for geometry or logic when they improve clarity.

### 5. Keep Constants And Configuration Obvious

Put gameplay constants such as screen size, speeds, cooldowns, and colors in predictable places.

- Use named constants instead of unexplained literal values.
- Group related constants together.
- Keep configuration simple and visible.

### 6. Comments Should Teach, Not Narrate

Add comments only when they clarify non-obvious logic, explain a gameplay invariant, or support student understanding.

Avoid comments that merely restate the code.

### 7. Type Hints Are Mandatory Almost Everywhere

Use type hints where they improve understanding, especially on public helpers or logic-heavy functions. Do not force verbose typing if it makes code much harder to read.

## Design Bias For This Project

Prefer a small number of understandable game objects and helper functions over a highly abstract engine design. Let larger organization choices come from the user's stated plan.

## Decision Rule

If two implementations both work, prefer the one that is easier for an introductory programming student to read, trace, and modify.
