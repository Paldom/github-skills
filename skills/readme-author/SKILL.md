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
4. **Build the top in three layers, whole before parts**: a reader who stops
   after any layer still has the point.
   - **One line**: H1 → hook (the outcome and the differentiator in one
     sentence, plain category words — not "X is a utility library") → nav row
     (`Quick start · Features · Docs`, only to anchors that exist) → ≤5 badges
     (CI, static license; version/coverage only if real; verify the workflow
     file exists).
   - **The big picture**: one overview block that shows the whole — what goes
     in, what comes out, the parts — then a pitch of ≤3 sentences: what it
     is, **who it is for**, what is different. The block is text by default:
     a one-line flow (`📂 **input** → ⚙️ **project** → ✅ **outcome**`) or a
     table naming every part; a small Mermaid diagram when the flow branches
     or loops; for an app, its best screen. Not a generated image. Never open
     on one command's output: a terminal demo is proof for the quick start,
     not the picture.
   - **Benefits**: a `What you get` bullet list of 4–6 lines, each opening
     with one emoji, then the benefit in bold as the reader's outcome, then
     one line of how or proof (block in the templates). A list, never a table:
     an emoji alone in a table cell reads as decoration. Benefits, not a
     feature inventory — that table comes later.
   - **Then try it**: prerequisites, the first copy-pasteable command within
     ~300 words of prose, real output or the mocked demo right after it.
   - Projects with a logo: the centered hero stack (templates reference).
5. **Fill the rest: full coverage, compact form.** Budget by position, not by
   total length — every section a stranger needs is present, each in its
   densest honest format:
   - features, commands, options, env vars, platforms → tables (feature →
     what you get → link), benefit-phrased;
   - why this over the alternative → comparison table of checkable facts that
     concedes where the alternative wins, or three evidenced bullets;
   - alternative paths, step-by-step walkthroughs and long-tail detail →
     `<details>` folds with a summary that says what is inside, grouped under
     the section they belong to; one path flagged "(Recommended)";
   - how it works → the diagram plus 2–3 sentences or numbered steps;
   - limits → a short Limitations / "when not to use it" list;
   - link out only to depth `docs/` already holds (full reference,
     architecture, process); the footer is two short sections, not five stubs.
6. **Make it visual in README style: text first, then Mermaid, then an
   image.** Take the first rung that carries the information (forms under
   "Text first" in the playbook):
   - **Markdown and typography**: tables, the flow line, numbered steps, a
     file tree, folds, bold on the value that matters. Numbers go in a
     results table or a stat strip, never a chart image. Emoji open the
     benefit bullets and the flow-line segments only (one set; never in
     headings or table cells).
   - **Mermaid** when arrows carry meaning: a branch, a loop, several actors.
   - **A real capture**: the app's screen, the mocked terminal demo after the
     first command, a screenshot or clip beside a headline feature.
   - **A compiled illustration** only when the user asks for one, or the
     structure is the pitch and neither a table nor a 12-node Mermaid
     diagram holds it; say why in the summary.

   Commit assets, link them by relative path, write alt text that says what
   the image shows, use `<picture>` where dark mode breaks one. No hosted
   widgets, hotlinked images or animated banners.
   - A missing capture is a task — make it with the companion skill ("Make
     the visuals" in the playbook: routing, theme, installs). Terminal demo →
     `cast-storyboard` → `cast-render`, always mocked and minimal: nothing
     runs, a few real output lines, one highlight, captioned as illustrative.
     Web-app tour → `walkthrough-storyboard` → `walkthrough-record`. A
     Mermaid diagram needs no skill (pattern in the playbook; `mermaid-draw`
     for its lint only). The rare illustration → `diagram-brief` →
     `illustration-draw`, from this project's brief, never a sample spec
     with the labels swapped.
   - One visual system: every generated visual uses one theme (`studio`
     unless told otherwise, terminal demo included), one visual moves, and
     each source (storyboard, spec) is committed beside its asset. If the
     project already has marketing assets or automation, plug into them —
     same theme, same sources — instead of starting a parallel set.
   - Skill missing, or no capture possible now? Never link a file that does
     not exist: show real command output in a code block as the stand-in,
     name the install, and give the user a shot list (path, what to show).
7. **Rewriting or restructuring an existing README? Compact means fewer
   words, not the same words folded away.** Every section the old README has
   keeps a place in the new one, rewritten to its densest form: a one-line
   gist, then prose → table, procedure → numbered steps. Budget: the whole
   file about 250–400 lines, folds included.
   - Depth `docs/` already holds is linked from its section, not repeated.
   - Detail found only in the README (a walkthrough, a checklist, a conflict
     table) stays, condensed, in a `<details>` fold under its section — a few
     folds, not one per heading.
   - Do not create a new `docs/` file to park the old text, and do not paste
     the old text into folds unchanged: both read as "nothing was compacted".
   - Drop only repetition, filler and what you verified to be false; say what
     was cut. Never invent claims.

   Prove coverage against the old file:
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/readme_lint.py" README.md --before OLD_README.md
   ```
   Each `not carried over` line is a section to restore or account for. Add a
   TOC only if ~400 lines still show with the folds closed.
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
says who the project is for; ≤5 badges; the big picture (a flow line or parts
table, a small Mermaid diagram, or the app's best screen) and an emoji-led
benefits list before the first command, which still sits within ~300 words;
the demo after it, never as the opener; no generated image where Markdown or
Mermaid carries the same information; features, options, comparisons and
numbers as tables; on a rewrite, every section of the old README present in compact
form and the file within ~400 lines; task-based `##` headings without emoji (GitHub builds the sidebar
outline from them); an honest limitations or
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
- `scripts/readme_lint.py` — deterministic structure, order, link, image and
  scannability checks, plus `--before OLD.md` coverage of a rewrite; non-zero
  exit on errors (`--self-test` checks the linter).
- Optional companion skills (not bundled — `npx skills add <repo>` once):
  `Paldom/terminaltor` (terminal demos), `Paldom/diagram-skills` (Mermaid review,
  the rare illustration), `paldom/screenshooter` (web-app tours), `paldom/noslop`.
