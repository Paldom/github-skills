---
name: readme-author
description: Writes, restructures, or syncs a GitHub README that sells the project - hook, visual proof (screenshots, diagram, feature table), quick start, compact but complete, easy to skim. Use when asked to write, improve, or review a README (library, CLI, web app), or it is bloated, hard to overview, or outdated. Not for repo topics, social preview, community files, profile READMEs, or docs sites.
license: MIT
argument-hint: [path-to-README or project description]
---

# readme-author

Produces READMEs that sell the project the way a good landing page does. Within
the first screen a visitor knows **what this is, who it is for, why it beats what
they use now, and how to try it** — and can find everything else at a glance.
Default model output misses this in predictable ways: a thin install-and-usage
stub or a prose wall, feature bullets with no proof, no visuals, hype where
evidence should be, invented commands. The thesis: **sell with proof, not
decoration.**

## When NOT to use

- Repo description, topics, social preview, search visibility → `repo-discoverability`.
- CONTRIBUTING/SECURITY/SUPPORT and other community files → `community-health`.
- Personal profile READMEs (`github.com/user/user`) → out of scope; decline politely.
- Documentation sets and docs sites (tutorials, guides, API reference) →
  `docs-author` for the content, `docs-site` for the GitHub Pages pipeline.

## Workflow

1. **Inspect before writing.** Read the repo: language, real install path
   (`pyproject.toml`, `package.json`, `Cargo.toml`, Makefile…), real run/test
   commands, existing docs, CI workflow names — and the selling material that
   already exists: screenshots, logo, demo, benchmarks, examples, docs site,
   registry page. Every command in the README must be copy-pasteable and true —
   never invent installation steps, and re-verify the ones an existing README
   carries (a registry install must resolve to this project).
2. **Fill the pitch brief** — five lines, in your reply, not in a file:
   category · audience · the pain it removes · the alternative readers use
   today and the honest difference · the proof you can show. Fill it from the
   repo and the user; check a fact about another tool against that tool's own
   docs before stating it. A line you cannot fill is one round of questions, or
   an element you leave out — **never** invented stars, users, logos, quotes,
   or benchmark numbers.
3. **Plan coverage and shape.** Read `references/readme-playbook.md`. From its
   coverage map, list the sections this project type needs, each in its
   compact form; take the matching skeleton (library / CLI / web app) from
   `references/readme-templates.md`.
4. **Build the first screen**: H1 → hook → nav row → ≤5 badges → hero visual →
   pitch → first command.
   - Hook: the outcome and the differentiator in one sentence, in plain
     category words — not a label like "X is a utility library".
   - Pitch (≤3 sentences, intro block ≤ ~120 words): what it is, **who it is
     for**, what is different from the alternative.
   - Nav row: `Quick start · Features · Docs` anchors, only to targets that exist.
   - Badges: CI, license (static shields badge), version/coverage only if real.
     Verify the workflow file exists before adding its badge.
   - The first copy-pasteable command lands within ~300 words of prose, with
     prerequisites directly before it and real output after the first
     command that prints a result.
   - Projects with a logo: render the top as the centered hero stack (markup,
     dark/light `<picture>`, badge strip in the templates reference).
5. **Fill the rest: full coverage, compact form.** Budget by position, not by
   total length — every section a stranger needs is present, each in its
   densest honest format:
   - features, commands, options, env vars, platforms → tables (feature →
     what you get → link), benefit-phrased;
   - why this over the alternative → comparison table of checkable facts that
     concedes where the alternative wins, or three evidenced bullets;
   - alternative paths (per OS, per framework) and long-tail detail →
     `<details>`, one path flagged "(Recommended)";
   - how it works, where the coverage map calls for it → a diagram plus
     2–3 sentences;
   - limits → a short Limitations / "when not to use it" list;
   - depth (full reference, architecture, process) → links to `docs/` and the
     community files; the footer is two short sections, not five stubs.
6. **Make it visual with visuals that carry information** — one per job: the
   hero shows it working, a screenshot or clip proves a headline feature, a
   diagram explains the flow. Commit assets to the repo, link them by relative
   path, write alt text that says what the image shows, and use `<picture>`
   for logos and diagrams that break in dark mode. No hosted widgets, hotlinked
   images, animated banners, or emoji-decorated headings.
   - A missing visual is a task — make it with the companion skill ("Make the
     visuals" in the playbook: routing, theme, installs). Terminal demo →
     `cast-storyboard` → `cast-render`, always mocked and minimal: nothing
     runs, a few real output lines, one highlight, captioned as illustrative.
     How it works → `mermaid-draw`. Hero or architecture image for a project
     with no UI → `diagram-brief` → `illustration-draw`, requested as a
     committed README image. Web-app tour → `walkthrough-storyboard` →
     `walkthrough-record`.
   - One visual system: every generated visual uses one theme (`studio`
     unless told otherwise, terminal demo included), one visual moves, and
     each source (storyboard, spec) is committed beside its asset. If the
     project already has marketing assets or automation, plug into them —
     same theme, same sources — instead of starting a parallel set.
   - Skill missing, or no capture possible now? Never link a file that does
     not exist: show real command output in a code block as the stand-in,
     name the install, and give the user a shot list (path, what to show).
7. **Rewriting or restructuring an existing README?** Move content, don't
   delete it (drop only what you verified to be false, and say so):
   compact it in place (table, `<details>`) or move it to `docs/*.md` with a
   link left behind, and list what moved where. Never invent new claims while
   restructuring. Add a TOC only if the result still exceeds ~400 lines.
8. **Syncing after code changes (drift)?** Don't rewrite — diff first, then apply
   the playbook's drift map (dependency → Installation, env var →
   Configuration, endpoint/command → Usage, feature → Features; removed →
   prune, deprecated → mark with the replacement), then search the whole
   README for the old identifiers and prune every hit. Preserve the existing
   tone and structure. Verify commands **safely**: static checks (referenced
   files/flags/scripts exist) and non-destructive local dry-runs only — never
   anything mutating, networked, or secret-requiring; list what was left
   unverified.
9. **Lint, then de-slop.** Run it, fix every ERROR, and resolve each WARN or
   say why it stands:
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/readme_lint.py" README.md
   ```
   Then strip AI-writing tells: `/slop-lint` and `/deslop` when the noslop
   skills are installed (else recommend `npx skills add paldom/noslop`).
10. **Show the result** with the pitch brief, a one-paragraph rationale of the
    ordering choices, and anything left for the user (shot list, unverified
    commands, questions the brief could not answer).

## Output spec

A README.md where: exactly one H1; a hook directly under it and a pitch that
says who the project is for; ≤5 badges; a hero visual (or a shot list in the
summary); a working quick start whose first command sits within ~300 words;
features, options and comparisons as tables; task-based `##` headings without
emoji (GitHub builds the sidebar outline from them); an honest limitations or
status note; every relative link and image resolves, every image has alt text;
no hype words ("blazing", "revolutionary", "game-changing"); no invented proof;
no placeholder left unmarked. `scripts/readme_lint.py` exits 0.

## Gotchas

- **New/empty repo**: derive the hook from the user's idea and add **no**
  badges for CI/registries that don't exist yet, no comparison numbers, no
  screenshots. Placeholder policy: unknowns use `<angle-bracket-placeholders>`,
  are allowed **only** in this not-yet-built case, and must be listed in your
  summary — the linter warns on any left outside code blocks, and a published
  README must have none.
- **Nothing to sell with yet** (no demo, no numbers, no adopters): say less.
  A precise hook, a working quick start and an honest status line outsell
  padded claims.
- GitHub alerts (`> [!IMPORTANT]`): one or two per README, never nested in
  `<details>`, lists or tables — they fall back to a plain blockquote there and
  on every non-GitHub renderer.
- Also published to a registry? PyPI needs absolute `https://` image URLs
  (`twine check dist/*`); Mermaid and `<picture>` are GitHub-only.
- A mocked demo or an illustration curates, never invents: every on-screen
  line and number is something the tool really prints or the repo states.
- Tone: second person, active voice, short sentences a non-native reader follows.

## Files

- `references/readme-playbook.md` — pitch brief, first-screen budgets, coverage
  map, visual plan and theme, tone, drift map, anti-patterns, checklist.
- `references/readme-templates.md` — copy-adapt skeletons (library, CLI, web
  app) plus table, diagram, hero and collapsible blocks.
- `scripts/readme_lint.py` — deterministic structure, link, image and
  scannability checks; non-zero exit on errors (`--self-test` checks the linter).
- Optional companion skills (not bundled — `npx skills add <repo>` once):
  `Paldom/terminaltor` (terminal demos), `Paldom/diagram-skills` (diagrams,
  hero illustrations), `paldom/screenshooter` (web-app tours), `paldom/noslop`.
