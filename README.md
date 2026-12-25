<div align="center">
  <img src="./assets/hero.svg" alt="Atharv More · ThouSyntaxTerror — profile header" width="100%" />
</div>

<div align="center">
  <sub>
    <a href="https://github.com/ThouSyntaxTerror?tab=achievements">achievements</a> ·
    <a href="https://github.com/ThouSyntaxTerror?tab=repositories">repositories</a>
  </sub>
</div>

<br />

## About

I build software with **Python and TypeScript**, with experience across web applications, local AI, and geospatial analysis. I enjoy working through the details: designing APIs, structuring data, evaluating models, and making the interface feel straightforward.

Working with real data has taught me to question the output, check the edge cases, and be clear about what a system can reliably do. Currently, I'm interested in retrieval systems, local inference, and better tools for everyday work.

<br />

## Toolkit

**Applications** — Python, TypeScript, JavaScript, React, Next.js, FastAPI, Streamlit<br />
**AI & data** — Ollama, FAISS, Sentence Transformers, scikit-learn, NumPy, Pandas, Optuna<br />
**Storage & maps** — SQL, PostgreSQL, Supabase, SQLite, Leaflet<br />
**Workflow** — Git, Vercel, pytest, Vitest

<br />

## Selected work

| project | what it is | stack |
| :--- | :--- | :--- |
| Johnson *(private)* | Lift installation planning and field operations | `Next.js` `TypeScript` `Supabase` `Leaflet` |
| ScaffoldAI *(private)* | Local Socratic tutor with source grounded hints | `Python` `Ollama` `FAISS` `Streamlit` |
| Nightlight / Inferentia *(private)* | Hackathon exploration of satellite nightlights and power reliability | `Python` `NumPy` `Pandas` `Leaflet` |
| [PathSnap](https://github.com/ThouSyntaxTerror/PathSnap) | Team project reconstructing road routes from GPS observations | `scikit-learn` `Optuna` `FastAPI` `Viterbi` |

<br />

## Open source

**Merged contributions**

- rattle-doctor [#2](https://github.com/Zdgsd/rattle-doctor/pull/2) and [#3](https://github.com/Zdgsd/rattle-doctor/pull/3) fixed the AnTT primer check for paths containing spaces and added a Windows ARM64 warning for missing x86-64 emulation.
- [Hugging Face Sentence Transformers #4646](https://github.com/huggingface/sentence-transformers/pull/4646) · Fixed a float16 rounding error in clustering. In [Tom Aarsen's test on 50,000 Quora questions](https://github.com/huggingface/sentence-transformers/pull/4646#issuecomment-7915240242), cluster members below the 0.75 similarity cutoff dropped from **13 to 0**.
- [Hugging Face Sentence Transformers #4669](https://github.com/huggingface/sentence-transformers/pull/4669) · Stopped paraphrase evaluation from storing unlabeled pairs. In a 400-sentence test, the evaluator retained **2 label entries instead of 159,600** with the same average precision.
- [python-chess #1248](https://github.com/niklasf/python-chess/pull/1248) · Kept a shared engine result available when one of several callers cancels its wait.
- [python-chess #1247](https://github.com/niklasf/python-chess/pull/1247) · Preserved each CPU’s analysis line and each move’s refutation across separate engine messages.
- [python-chess #1246](https://github.com/niklasf/python-chess/pull/1246) · Fixed the UCI parser so single-CPU engines can omit the CPU number without losing the first move of an analysis line.

[Technical notes, code reviews and test results →](CONTRIBUTIONS.md)

<br />

## In numbers

<div align="center">
  <img width="100%" src="./assets/telemetry.svg" alt="Public GitHub stats, current and best contribution streaks, and the last 28 days of activity" />
</div>

<sub>Streaks use GitHub’s public calendar. Today stays open until the day ends. The best streak covers the year shown.</sub>

<br />

## The long game

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/contributions-static.svg" />
  <img src="./assets/contributions.svg" width="100%" alt="Asteroid Sweep: a rocket follows a flight path through my real contribution calendar, firing at activity cells that break into fragments. Brightness shows contribution intensity." />
</picture>

<sub>Updated daily from GitHub. [Static version](assets/contributions-static.svg).</sub>
