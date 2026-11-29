# Space Profile Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans to implement this plan in this session.

**Goal:** Create the approved profile README and daily rocket contribution animation.
**Architecture:** Markdown links to repository-owned SVG panels. A Python standard-library generator reads the public GitHub profile and calendar; Actions updates the assets daily.
**Tech Stack:** Markdown, SVG/SMIL, Python 3.12, GitHub Actions.
**Spec:** ../specs/2026-11-29-space-profile-design.md

## Global Constraints
- No private operational data or excluded projects in the README.
- Represent implemented stacks accurately; no fabricated metrics.
- Validate network responses before replacing generated assets.
- Limit workflow write access to repository contents; never use a personal token.

## Review Focus
- Missing/changed calendar markup must fail without replacing graphics.
- An empty contribution year must still render without fictitious asteroids.
- All text must remain valid XML, including ampersands.
- Project summaries must avoid unverified claims and private source details.
- Motion must have a static alternative and text equivalents.

## Task 1 — Generator and graphics
- [x] Write failing parser/renderer checks for empty, malformed and populated calendars.
- [x] Implement scripts/generate_profile.py with parse_calendar(html) and render_mission(days, total, animated=True).
- [x] Generate hero, project cards, public signal metrics and static/animated contribution panels.
- [x] Run the focused checks and inspect rendered assets.

## Task 2 — README and refresh workflow
- [x] Create README.md with the approved introduction, real stacks and private-project labels.
- [x] Add a daily/manual workflow and generator maintenance notes.
- [x] Check every local image reference, XML document and workflow syntax.
- [x] Render a preview and publish the approved profile and verify the first workflow run.

## Execution result

Published approved design to main. Four generator checks pass. Desktop SVG preview inspected; mobile preview has no horizontal overflow. Fresh review found rocket exhaust could overlap the legend; a failing clearance check reproduced it, the footer was moved down, and all four checks passed. GitHub rendered README and local image URLs verified. First refresh workflow run 46264309282 completed successfully. No private project source or operational records were published.
