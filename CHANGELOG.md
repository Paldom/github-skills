# Changelog

All notable changes to this repository's skills are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning: [SemVer](https://semver.org) on the plugin manifest
(breaking skill-interface change → major, new skill → minor, fix → patch).

## [Unreleased]

## [0.6.1] - 2026-12-07

### Changed
- `readme-author` builds the top whole before parts: one line, then the big
  picture (an overview block and the pitch), then a `What you get` list of
  emoji-led benefits (a list, never a table), then the first command. A
  terminal demo is proof for the quick start and no longer opens the page;
  the linter warns when a clip comes before an overview image.
- `readme-author` is visual in README style, text first. The big picture is
  a one-line flow or a parts table, a small Mermaid diagram when the flow
  branches, an app's best screen — not a generated image. Numbers go in a
  results table or a stat strip with their source, not a chart image. A
  compiled illustration (`illustration-draw`) is the last resort: only when
  the user asks for one or the structure fits neither a table nor a 12-node
  Mermaid diagram, justified in the summary, never from a sample spec. New
  template blocks: flow line, parts table, results table, stat strip, and a
  Mermaid pattern with one highlighted node that follows GitHub's light or
  dark theme. The linter counts a table or a flow line as the visual.
- `readme-author` compacts a rewrite by rewriting it: every old section keeps
  a place in its densest form, depth `docs/` already holds is linked instead
  of repeated, README-only detail is condensed into a few `<details>` folds,
  and the file lands at about 250–400 lines. No new `docs/` file to park old
  text, no old text folded away unchanged. `readme_lint.py README.md --before
  OLD_README.md` lists old sections with no counterpart and warns when under
  a third of the old words remain.

## [0.6.0] - 2026-12-07

### Changed
- `readme-author` now writes READMEs that sell the project: a five-line pitch
  brief (category, audience, pain, alternative, proof) before any text, a
  first-screen budget (first command within ~300 words of prose), a coverage
  map that pairs every section with its compact form (feature, comparison and
  option tables, `<details>`, Mermaid), and a visual plan of one self-hosted
  visual per job. Templates rebuilt around hook → proof → first command, with
  new feature-table, comparison, fit-check, screenshot-grid and FAQ blocks.
  Distilled from a ~1,000-source research pack on GitHub READMEs (2026
  measurements of top repositories; GitHub and PyPI rendering docs).
- `readme-author` makes a missing visual instead of leaving the slot empty:
  it routes each one to the companion skill that builds it from a source file
  and keeps that source beside the asset. Terminal demos are mocked and
  minimal (`cast-storyboard` → `cast-render` from `Paldom/terminaltor`:
  nothing runs, a few real output lines, one highlight, labelled
  illustrative); diagrams come from `Paldom/diagram-skills` (`mermaid-draw` in
  Markdown, `illustration-draw` for a committed hero or architecture image).
- One theme for every generated visual: `studio` by default, with a terminal
  palette derived from the same design tokens so the demo matches the
  illustrations. One visual moves per README, and existing marketing assets or
  automation in a project are reused instead of duplicated.
- `repo-discoverability` points the social preview at the README hero's
  illustration spec (recompiled at 1280×640) so the share card matches.
- `readme_lint.py` checks more of what the playbook asks for: HTML `<img>` and
  `<picture>` images (missing files, alt text, hotlinks), a README with no
  visual, how deep the first code block sits, long paragraphs, nested or
  excess alerts, and relative targets of HTML `<a href>` links. `--self-test`
  exercises the rules.

### Fixed
- `readme_lint.py` rejected the hero stack the skill itself recommends
  (`<h1 align="center">` was not recognized as the H1), did not count HTML
  badges toward the cap, and reported root-relative targets (`/docs/x.png`)
  as missing.

## [0.5.0] - 2026-08-31

### Added
- Adopted the current skillskit gate: executed trigger evals scoring every trigger
  prompt against every skill description (rank-1 routing accuracy 87.2%), a security
  scan over skill content and bundled scripts, ruff lint and format, README-shape
  validation, pre-commit hooks and a write-time lint hook.

### Changed
- Skill descriptions sharpened where the eval gate showed a sibling outranking a
  skill on its own trigger prompts, or a stated non-trigger matching better than any
  trigger. Fixes changed the scope boundary, not just the wording.

### Fixed
- Findings the new lint gate surfaced in this repo's own scripts, fixed at the
  source; where a rule was wrong for a line it is suppressed there with its reason.


## [0.4.0] - 2026-07-22

### Changed
- `readme-author` learned the exemplar layer, distilled from reading 20 of the
  best READMEs on GitHub (awesome-readme canon): centered hero stacks and nav
  rows, design-system badge strips, dark/light `<picture>` images,
  per-use-case collapsibles, persona routers, per-category exemplar study
  list — plus demo-GIF creation via the optional paldom/terminaltor and
  paldom/screenshooter subskills and a de-slop pass via paldom/noslop.
- `docs-site` learned docs-landing-page anatomy from 12 live github.io
  exemplar sites: hero vs docs-first decision rule, clicks-to-runnable
  metric, header kit, prerendered-landing rule, redirect-stub rule.
- `docs-author` gained the optional paldom/noslop de-slop pass on docs prose.

## [0.3.0] - 2026-07-21

### Added
- `docs-author` — plans/writes/restructures documentation content: Diátaxis-shaped
  structure applied iteratively (never four empty folders), minimal viable doc set,
  per-mode page recipes, verified runnable examples, README-to-docs graduation,
  drift prevention; deterministic `docs_lint.py` gate (links, orphans, structure).
- `docs-site` — GitHub Pages docs publishing: generator choice by ecosystem
  (incl. the Material-for-MkDocs maintenance-mode caveat), the official
  configure/upload/deploy-pages workflow with exact permissions, base-path and
  `.nojekyll` and custom-domain pitfalls, docs CI, mike-vs-artifact versioning
  decision; `check_pages_setup.py` static gate. Facts verified against
  docs.github.com July 2026.

### Changed
- `readme-author` and `repo-audit` now route documentation-set and docs-site work
  to the new docs skills; README and setup prompt say "six core skills" for the
  orchestrated set now that the catalog is larger.

### Fixed
- Portable `${CLAUDE_SKILL_DIR}` script paths and the owner-only git policy in
  the agent rules; setup prompt kept under its 4000-character limit.

## [0.2.0] - 2026-07-05

### Changed
- `readme-author` learned drift-sync: a code-change → README-section map
  (dependencies → Installation, env vars → Configuration, commands/endpoints →
  Usage, removals → prune), plus global-audience readability rules and
  GitHub alert callouts — distilled from an ecosystem survey of README skills.

### Fixed
- Modernized CI runtimes and broadened install channels.

## [0.1.0] - 2026-07-04

### Added
- skills.sh distribution: `npx skills add Paldom/github-skills` quick start, repo-page
  groupings (`skills.sh.json`), a `skills-sh` CI job mirroring the consumer
  install, `docs/deploying.md`, and the bundled `publish-repo` skill.
- `docs/setup-prompt.md` — paste-ready `/goal` prompt orchestrating the six
  core skills against a target repo (audit → four parallel fix agents →
  protections → re-audit), linked from the README quick start.
- `readme-author` — writes/restructures professional project READMEs (front-loaded
  structure, badge discipline, copy-pasteable quick start) with a deterministic
  `readme_lint.py` gate and per-type templates.
- `repo-discoverability` — GitHub-native findability: description, topics, social
  preview, name/H1 alignment; read-only `check_discoverability.py` audit.
- `community-health` — CONTRIBUTING/CODE_OF_CONDUCT/SECURITY/SUPPORT/GOVERNANCE/
  FUNDING/CODEOWNERS/LICENSE tailored to the repo; `check_health_files.py` gate.
- `issue-pr-templates` — YAML issue forms + config.yml routing + PR template +
  starter labels; schema validation via `validate_forms.sh`.
- `repo-protections` — rulesets, secret scanning/push protection, Dependabot,
  PVR, Actions hardening; read-only `check_protections.py` audit.
- `repo-audit` — scored six-category gap report with owner-skill routing;
  mechanical `collect_evidence.py` collector.
- Repository scaffolded from the skills template.
