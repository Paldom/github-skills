# README Playbook — Writing a README That Sells the Project

Content and structure only: what to write, in what order, and in which format.
Repo metadata (description, topics, social preview) and community-health files are
covered by sibling skills — do not handle them here.

The thesis: **sell with proof, not decoration.** A visitor is convinced by a clear
claim, a visual that shows it, and a command that works — in that order, on the
first screen — and stays convinced when everything else is easy to find.

## Contents

- [The first screen](#the-first-screen)
- [Sell it: the pitch brief](#sell-it-the-pitch-brief)
- [Canonical section order](#canonical-section-order)
- [Coverage map: comprehensive but compact](#coverage-map-comprehensive-but-compact)
- [The hook and the one-liner](#the-hook-and-the-one-liner)
- [Badge discipline](#badge-discipline)
- [Visual plan](#visual-plan)
- [Installation and first-success usage](#installation-and-first-success-usage)
- [Length and navigation](#length-and-navigation)
- [Tone rules](#tone-rules)
- [Keep it true: the drift map](#keep-it-true-the-drift-map)
- [Anti-patterns](#anti-patterns)
- [Study the exemplars](#study-the-exemplars)
- [Pre-publish checklist](#pre-publish-checklist)

## The first screen

Treat the README as a landing page, not a document. Within ~10 seconds of landing,
a skimming visitor must be able to answer:

1. **What is this, and is it for me?** (one sentence)
2. **Why should I care?** (the benefit / why it beats what I use now)
3. **How do I try it?** (copy-paste commands)

Front-load all three: title, hook, badges, one visual, and the first command come
before any philosophy, architecture, or feature catalog. Budgets for the top:

| Element | Budget | Why |
|---|---|---|
| Title | within the first 5 non-empty lines | The page must name itself before anything else. |
| One sentence saying what it is | directly under the title, before the badges pile up | Big projects drift toward ~430 characters of logo and badge chrome before the first explanatory line — a pattern to avoid, not copy. |
| Hero visual | within the first ~20 lines | The image is what a scanning eye stops on. |
| First copy-pasteable command | within ~300 words of prose | Half of the 30 most-starred CLI READMEs reach it within ~260 words, while their total length ranges from 125 to 16,549 words: **position beats length.** |

Test it: read only the repo name, hook, and first paragraph. If a stranger cannot
answer "what / for whom / what outcome / what next", rewrite the top.

**The first screenful is a landing page (identity, proof, action); everything
after the fold is reference a visitor navigates, not reads.** Link depth out when
a docs site exists (top projects cover whole platforms in ~120 lines this way);
inline reference only when the README *is* the docs (small libraries) — then
organize the depth with tables, collapsibles and navigation instead of cutting it.

## Sell it: the pitch brief

Before writing any README text, fill five lines. They are the raw material for
the hook, the pitch paragraph, the Why section and the comparison.

| Line | Question | Becomes |
|---|---|---|
| **Category** | What kind of thing is this, in the words people search for? | the noun in the hook |
| **Audience** | Who is it for, in which situation? | "for [audience] who [situation]" in the pitch |
| **Pain** | What does it remove or make possible? | the outcome in the hook |
| **Alternative** | What do they use today, and what is honestly different? | Why section, comparison table, "when to use X instead" |
| **Proof** | What can be shown: output, screenshot, benchmark, adopters, tests? | hero visual and the proof beside each claim |

Rules:

- **Fill it from evidence** — the code, docs, package metadata, issues, and the
  user. A line you cannot fill is one round of questions to the user, or an
  element you leave out. **Never invent proof**: no made-up stars, download
  counts, "trusted by" logos, testimonials, or benchmark numbers.
- **Say who it is for.** Around nine in ten READMEs never do, at every project
  size. One clause fixes it and lets the wrong reader leave early.
- **Proof sits next to the claim.** "Fast" → a number or chart with a link to
  the method. "Simple" → the three-line example. "Readable output" → the
  screenshot. A claim with no available proof is cut or reworded as a plain fact.
- **Position against what the reader already knows** ("open-source alternative
  to X", "like Y, without Z") when it is accurate. It is the fastest way to
  place the project, and those are the words people search for.
- **Compare honestly.** A comparison earns trust only when every cell is a
  checkable fact and at least one row or line concedes where the alternative is
  the better choice. Keep it to about 5 rows × 4 columns in the README; a full
  matrix belongs in docs.
- **Facts about an alternative come from its own docs or from the user, not
  from memory.** Look them up before you state them. If you cannot, compare
  against doing the job by hand — a comparison the repo itself evidences — and
  ask the user which tools their readers weigh it against.
- **State the limits.** A short "Limitations" or "When not to use it" list —
  what it deliberately does not do, what is not supported or not verified yet —
  builds more trust than a longer feature list. Be specific: name the thing and
  what happens instead, not "may have bugs".
- **Social proof only when real and durable**: a registry download badge, named
  adopters with public evidence, a contributor count. Skip figures you will not
  maintain; a stale number reads as neglect.
- **One primary action.** The first screen leads to one thing: run the first
  command (or open the live demo, or download). Docs, community and everything
  else form the secondary nav row.
- **One tagline everywhere.** The hook should match the repo's About
  description, the package metadata and the website headline. Hand the
  About/topics update to `repo-discoverability`.

## Canonical section order

Order sections by the visitor's journey. Each block has one job; do not let a
section do another block's job.

| # | Block | Sections | The block's job |
|---|-------|----------|-----------------|
| 1 | **Identity** | H1, hook, nav row, badges | Say what it is and for whom in one glance. H1 = project name, nothing else. |
| 2 | **Proof** | Hero visual | Show it working before asking the reader to do anything. |
| 3 | **Activation** | Quick start (install + first run + expected result) | Zero to "it works" with copy-paste commands. |
| 4 | **Conviction** | Why / comparison, Features | Answer "why this one?" and "what else can it do?" in scannable form. |
| 5 | **Expansion** | Usage examples, Commands or API surface, Configuration, How it works | Serve the reader who decided to use it. Link out for depth. |
| 6 | **Reassurance** | FAQ, Limitations, Status | Remove the last doubts; be honest about fit and maturity. |
| 7 | **Participation and governance** | Contributing + support links, License | Two short stubs that link to the real files. |

Rules for the order:

- **Conviction before instructions, but the command stays early.** Hook, hero
  visual and at most three lines of "why" are the conviction that precedes the
  quick start; the long form (feature table, comparison) follows it. For apps
  with a heavy setup, the "first command" is the live-demo link, a one-line
  `docker run`, or a download button, and the feature grid may come before
  self-hosting steps.
- Never place governance or participation content above activation.
- Small projects may stop after Conviction — omit sections rather than pad them.
- When several install or usage paths exist, flag one "(Recommended)" and
  demote the rest.
- If the project is beta, experimental, or unmaintained, say so in a Status
  line near the top — surprising a contributor later erodes trust.
- Projects with a visual identity render the identity block as a centered
  **hero stack** (logo → hook → nav row → badges → visual) using GitHub's
  sanitized HTML subset — markup in `readme-templates.md`. A nav row
  (`Quick start · Features · Docs`) under the hook is more common in top
  READMEs than a list TOC.

## Coverage map: comprehensive but compact

What separates well-adopted projects is **more sections, not more prose**: in a
2,069-README benchmark the top decile by stars covers a median of 5 of 13
checked sections, the bottom half 2. The sections most often missing: FAQ, how
it works, who it is for, prerequisites, support, examples, a feature list.
Cover what a stranger needs, and give each section its densest honest form.

● required · ○ when it applies · – skip

| Section | The visitor's question | Compact form | Lib | CLI | App |
|---|---|---|---|---|---|
| Hook + who it is for | What is it, is it for me? | one sentence + a pitch of ≤ 3 sentences | ● | ● | ● |
| Hero visual | Does it work, what does it look like? | one screenshot or GIF; library: code with its real output | ○ | ● | ● |
| Quick start | How do I try it? | prerequisites line + one block of ≤ 5 commands + expected result | ● | ● | ● |
| Why / comparison | Why this over what I use? | three bullets, or a ≤ 5-row table | ● | ○ | ○ |
| Features | What else can it do? | table: feature → what you get → link | ● | ● | ● |
| Usage examples | How do I do my task? | 2–3 examples, simple → advanced; the rest in `<details>` or `examples/` | ● | ● | ○ |
| Commands / API surface | What is the surface? | table of commands or entry points + link to the full reference | ● | ● | – |
| Configuration | What can I change? | table: option · default · effect (env vars the same way) | ○ | ● | ● |
| Requirements / compatibility | Will it run for me? | one line before the install command, or a matrix table | ● | ● | ● |
| How it works | Can I trust or extend it? | Mermaid diagram (≤ ~8 nodes) + 2–3 sentences | ○ | ○ | ● |
| FAQ / troubleshooting | The question everyone asks | ≤ 5 `<details>`, one per question | ○ | ○ | ○ |
| Limitations / status | When should I not use it? | 3–5 bullets, or a "use it when / look elsewhere when" table | ● | ● | ● |
| Docs and links | Where is the depth? | the nav row + one link list | ● | ● | ● |
| Contributing + support | How do I help or get help? | two lines + links | ● | ● | ● |
| License | Can I use it? | one line | ● | ● | ● |

**Compaction devices** — pick the densest form that stays honest:

| Content shape | Use | Not |
|---|---|---|
| Parallel items with attributes (features, options, commands, env vars, platforms) | a table | nested bullets or paragraphs |
| Alternative paths (per OS, package manager, framework) | a table of one-liners; `<details>` per path when a path needs steps | every path inline |
| Long-tail detail (full option list, advanced setup, extra examples) | `<details>`, or a link to `docs/` | deleting it |
| A process or architecture | a Mermaid diagram | a paragraph or a full file tree (if a tree helps, list only the 5–8 files that matter) |
| Before/after, input/output | two code blocks or a two-column table | a description |
| Several screenshots | an HTML table, 2–3 per row, caption under each | a vertical stack of full-width images |
| Fit and limits | a two-column "use it when / look elsewhere when" table | a disclaimer paragraph |

**Link out instead** when: it is a full API or option reference; a section runs
past about one screen and is not the quick start; you are adding a sixth
`<details>` block; or only maintainers need it (release process, architecture
decisions). Moving is not deleting — every moved section leaves a one-line link.

**Emphasis by project type** — same map, different weight:

| Project type | Lead with / expand | Keep minimal or skip |
|---|---|---|
| **Library / package** | Install one-liner, smallest code example with output, why-over-alternatives, API surface overview + link to full reference | Heavy visuals, roadmap prose, deployment notes |
| **CLI tool** | Terminal GIF, install per platform (default first), real command output, a commands table, config file/env vars, exit codes | Web-style screenshots, long conceptual intros |
| **Web app** | Live demo link, hero screenshot, feature grid with screenshots, self-hosting with prerequisites + env table, how-it-works diagram, deployment notes | Deep API reference inline (link out instead) |
| **Data science / research** | The question it answers, data requirements and provenance, environment/reproducibility setup (lockfile, seed), how to reproduce results, one result figure | Marketing framing; reproducibility *is* the pitch |
| **End-user app (desktop/mobile)** | Store/download buttons or a download table by OS where Quick start would be; GIF demo; clone/run block as the secondary, developer path | Package-manager install prose as the primary path |

## The hook and the one-liner

Write it before anything else. Two forms, both valid:

> **Hook** — the outcome and the differentiator: "Parse, validate, and transform
> dates in 400 bytes. No dependencies."
>
> **One-liner** — **ProjectName** is a **[category]** for **[audience]** to
> **[outcome]** without **[pain point]**.

Use the hook as the bold line under the H1 and the one-liner as the first
sentence of the pitch paragraph, or just the one-liner when no sharp hook exists.

Rules:

- ≤ 10–25 words, one sentence, directly under the H1.
- **A hook sells, a description labels.** "MyLib is a utility library for
  JavaScript" gives no reason to pick it over the next one. Lead with the pain
  it kills and a true number when you have one.
- Name the category in plain words ("framework", "command-line tool", "invoice
  generator") — humans and search systems both key on it.
- Concrete beats abstract: "Block risky AI-generated pull requests before they
  reach main" beats "An extensible platform for modern workflows".
- A point of view is memorable ("The uncompromising code formatter") — use one
  only if the project really takes that stance.
- Do not start with "This is a..." or "A simple..." — lead with the capability.
- No marketing adjectives (see [Tone rules](#tone-rules)).

Follow with a pitch paragraph of **max three sentences**: what it is, who it is
for, why it is different. Title through pitch totals roughly **50–120 words**.

## Badge discipline

Badges are trust signals, not decoration: each should report something a reader
can act on. Use **at most five**, in one row, in the top block — one real
badge beats five decorative ones, and a badge you cannot build truthfully
(unknown owner, no workflow, no registry page) is left out:

| Badge | Signal | Source |
|-------|--------|--------|
| CI / build status | "Tests pass, project is maintained" | GitHub Actions workflow badge (`.../actions/workflows/ci.yml/badge.svg`) |
| Package version | "Released and installable" | Registry badge (npm, PyPI, crates.io) via shields.io |
| License | "You can legally use this" | Static shields.io badge, e.g. `img.shields.io/badge/license-MIT-green` |
| Coverage *(optional)* | "Tested seriously" | Coverage service badge |
| Downloads *(optional)* | Adoption proof | Registry badge |

Rules:

- Every badge must link to or reflect live data, except the license badge, which
  is fine as a static shield.
- Delete anything decorative: "made with ❤️", "PRs welcome", tech-logo walls,
  visitor counters. A badge wall reads as amateur and pushes the explanation
  below the fold.
- A broken or perpetually-red badge is worse than no badge — check them at
  release time. Badge services have outages, and GitHub's image proxy can keep
  serving the error image for a while afterwards; the GitHub-native workflow
  badge has the fewest moving parts.
- **Style badges as one designed element**: one shields style (`flat-square`
  or flat) and one color family; a uniform `labelColor` makes the row read as
  brand, not clutter (markup in `readme-templates.md`).
- End-user apps may swap CI badges for **social proof** (contributors, docker
  pulls, commit activity); concept-heavy libraries may drop badges entirely.
  No badge row beats a default gray pile.

## Visual plan

A README is visual when its **information** is visual: the product shown
working, facts in tables, structure in a diagram. Plan one visual per job:

| Job | Visual | Where |
|---|---|---|
| Show it working (hero) | App: screenshot of the best screen. CLI: mocked terminal GIF of one task. Library: code block with its real output. Agent skill, plugin or MCP server: a storyboarded session. Service or pipeline with no UI: a compiled architecture or before/after illustration. A chart, if the pitch is a number. | Directly under the hook and badges |
| Prove a feature | One tight screenshot or short clip per headline feature | Beside that feature: table cell, grid, or under its heading |
| Explain how it works | Mermaid diagram (a compiled illustration when the flow itself is the pitch) | How it works |
| Summarize and compare | Tables | Features, comparison, configuration |
| Identity | Logo (≤ ~120 px), dark/light variants | Hero |

Non-badge images are the element that most cleanly separates star bands in
measured READMEs (20% of 0–10-star projects have one, 61% above 5,000). That is
a correlation, not a growth lever — the reason to add a visual is that it
answers "what does this do" faster than prose.

Rules for every visual:

- **One idea per visual.** Crop tight, use realistic fake data, and redact
  with solid boxes (blur can be reversed; git history keeps every version).
- **Commit assets to the repo** — static images in `docs/assets/` (or
  `.github/assets/`), a generated demo with its source in `docs/demo/` — and link
  them by relative path, so forks and clones render. Paths are case-sensitive on
  GitHub. Never hotlink from an image host — hosts rot, get blocked by region,
  or shut down.
- **Alt text says what the image shows**, in under ~125 characters ("lazygit
  staging one line from a diff"), not "screenshot". Essential instructions never
  live only inside an image.
- **Text stays text.** Terminal output and code go in code blocks — searchable
  and copyable — never in screenshots of text.
- **Size and center with HTML attributes**: `<img width="800">`,
  `<p align="center">`. GitHub strips `style`, `class`, `id` and scripts.
- **Dark and light**: logos, diagrams and charts on transparent backgrounds need
  a `<picture>` with a `prefers-color-scheme` source (markup in
  `readme-templates.md`). Screenshots on solid backgrounds rarely do.
- **GIFs and clips**: one task, about ten seconds or less, under ~5 MB
  (GitHub's ceiling for an attached image or GIF is 10 MB). A short clip per
  feature beats one long GIF. When a companion skill renders the clip, its
  own size and type settings win over any number here.
- **Video**: upload an `.mp4`/`.mov`/`.webm` through GitHub's editor (an issue or
  PR comment box) and put the resulting `github.com/user-attachments/...` URL on
  its own line — it renders as a player. 10 MB on free plans, 100 MB on paid. A
  `<video>` tag pointing at a committed file does not give you a player.
- **Mermaid** renders natively on GitHub and diffs as text. Keep diagrams to
  12 nodes or fewer (split rather than exceed it) and quote labels that
  contain `( ) | :`.
- **Motion belongs to the demo.** No animated banners or typing-text SVGs:
  motion looping beside text distracts and fails WCAG's pause/stop/hide rule.
  An animated build of the architecture counts as the demo — one moving
  visual on the first screen, under ~10 seconds.
- **Hosted widgets are someone else's uptime.** Star-history charts, stats
  cards, visitor counters and third-party contributor images depend on servers
  the maintainer does not control; in 2026 several of the most-embedded ones
  were paused, froze on stale data, or shut down. A broken widget shows a broken
  image; a frozen one silently shows old numbers. Default to none.
- **Emoji**: optional as row icons in a feature table (one consistent set).
  Not in headings — they change the heading's anchor and read as generated — and
  not as decoration on every bullet.
- **Refresh with releases.** Name files by feature and re-capture when the UI
  changes; a stale screenshot is worse than none.
- **Other renderers**: PyPI does not resolve relative image paths — a README
  published there needs absolute `https://raw.githubusercontent.com/...` image
  URLs (verify with `twine check dist/*`). Mermaid, alerts and `<picture>` are
  GitHub features that degrade to code, blockquote and a plain image elsewhere.
  npm re-reads the README only on publish.

### Make the visuals

A missing asset is a task, not an excuse. Each visual has a companion skill
that makes it from a source file, so it can be regenerated when the project
changes. Use the skill when it is installed; when it is not, name the install
and fall back as the last column says.

| Visual | Make it with | Commit | Without the skill |
|---|---|---|---|
| Terminal demo — CLI, agent, skill or plugin | `cast-storyboard` → `cast-render` (mocked) | `docs/demo/demo.json` + `demo.gif` | Real output in a code block |
| How it works, in Markdown | `mermaid-draw` | the fenced block in the README | The Mermaid block in `readme-templates.md` |
| Hero, architecture, before/after or numbers image for a project with no UI | `diagram-brief` → `illustration-draw` (→ `diagram-animate` for a build GIF) | `docs/assets/<name>.png` + `<name>.spec.json` | Mermaid diagram |
| Web-app screenshots and tour | `walkthrough-storyboard` → `walkthrough-record` | `docs/assets/` PNG, GIF or mp4 | One clean hand-captured screenshot |
| A real terminal run — only when the user asks for one | `tape-demo` (scripted), or `cast-record` → `cast-redact` → `cast-render` (captured) | the `.tape` or redacted `.cast` + `.gif` | Shot list |

```bash
npx skills add Paldom/terminaltor
npx skills add Paldom/diagram-skills
npx skills add paldom/screenshooter
```

**Terminal demos are mocked, and as small as the story allows.**
`cast-storyboard` executes nothing: it compiles a short JSON storyboard into
a session, so the demo is deterministic and carries no machine state.

- One task. Two to four steps, a handful of output lines per step (a number
  in `out` elides the rest), one `**highlighted**` phrase — the line that
  proves the point. Trim `rows` to the tallest screen.
- Plain `cmd` steps for a CLI; the Claude-style session (`claude`, `prompt`,
  `tool`, `say`) only when an agent, skill or plugin is the product.
- No window chrome, banner, intro caption or second story. If it does not
  help a stranger see what the tool does, it is not in the storyboard.
- **Mocked is not invented.** Take every line from a real run, the tests,
  `--help` or the source, shortened at most. Never a made-up result, number
  or feature. Say the session is illustrative in the caption under the GIF.
- A scripted or captured real run (`tape-demo`, `cast-record`) is for the
  user who asks for one — real output or timing as evidence, a demo CI must
  keep in sync.

**One theme for every visual: `studio`.** It is the diagram skills' built-in
look (no `--design-system` flag) and the default for illustrations, the
Mermaid config and the terminal demo alike. Use another theme only when the
user names one or the repo ships its own `design-system.md` — then every
visual follows that one.

Render the storyboard in the studio palette (light canvas, ink text, one
amber highlight — the same colours as the illustrations):

```bash
agg --theme EEEFF4,232F3E,232F3E,E8563F,2E7A3F,B7791F,2F5FA8,5B4AAE,2F5FA8,5B6472,5B6472,E8563F,2E7A3F,B7791F,2F5FA8,5B4AAE,2F5FA8,232F3E --font-size 20 --fps-cap 24 --idle-time-limit 2 --last-frame-duration 3 docs/demo/demo.cast docs/demo/demo.gif
```

For another theme, fill the same 18 slots from its design-system tokens:

| Terminal slot | Token |
|---|---|
| background · foreground | `canvas` · `ink` |
| black · red · green | `ink` · `signal` · `series-2` |
| yellow (the highlight) | `accent` when it has ≥ 3:1 contrast on `canvas`, else `series-4` |
| blue · magenta · cyan · white | `series-1` · `series-3` · `series-1` · `muted` |
| bright black (faded lines, prompt) | `muted` |
| bright red … bright cyan · bright white | repeat red … cyan · `ink` |

**One visual system, connected to what already exists.**

- One visual moves per README. With both a terminal demo and an animated
  diagram, keep one moving and the other static, or merge them into one clip:
  `cast-render`'s `render_clip.py` renders the storyboard as an exact-size
  segment on the theme's background, ready to cut into the animation.
- The project already has marketing assets or automation — a launch or
  explainer animation, social cards, a landing page, a script or workflow
  that renders demos? Plug into it. Reuse its theme, storyboard and sources,
  add the README assets to that pipeline, and derive the README visuals from
  the same sources. Never start a second, differently styled set.
- The sources you create feed the rest: the storyboard renders as a video
  segment, and the illustration spec compiles again at 1280×640
  (`"canvas": {"w": 1280, "h": 640}`) for the repository's social preview
  (`repo-discoverability`) and for launch posts.

What the diagram skills need from you:

- **`mermaid-draw`** lints and reviews the diagram source and pins the
  theme's colours in a config block of about 25 lines. That fixes a light
  palette: list "check the diagram on github.com in dark mode" for the user,
  and use the compiled illustration instead if it does not read there.
- **`illustration-draw`** compiles a JSON spec into a designed SVG and PNG
  (architecture with numbered steps, flow, compare, before/after, timeline,
  metrics). Its router sends README work to Mermaid, so ask for it
  explicitly: "a committed image for the README hero". Embed the PNG render,
  not the SVG — SVG text is drawn with each viewer's fonts. Pass only numbers
  the repo or the user supplies. The image carries its own background, so it
  needs no `<picture>`; if the user asks for a dark variant, compile the same
  spec again with the shipped `midnight` theme and serve the pair through
  `<picture>`.
- **Every skill names the binaries it needs** (`agg`, Graphviz `dot`, Chrome
  for animated exports). Ask before installing anything, including the
  one-time `--allow-install` some scripts request.
- A user can also run the whole diagram chain themselves with
  `/illustrate <idea>` — put that in the shot list when you cannot draw now.

Also:

- UI libraries: the strongest proof chain is code block → "the result looks
  like this" screenshot → link to a live preview/sandbox.
- Collapsed example galleries can keep previews visible: put the GIF inside
  the `<details>` `<summary>` (markup in `readme-templates.md`).
- **Cannot produce the capture in this session?** Do not link a file that does
  not exist. Leave the image out, put real command output in a code block as
  the stand-in proof (CLI, library), and hand over a shot list: file path, what
  to show, size.

## Installation and first-success usage

This section decides whether people actually try the project.

**Installation rules:**

- Copy-pasteable, complete, in a fenced `bash` block. **Never write "see the
  docs for installation"** — put the default install command right here and link
  out only for alternative platforms/package managers.
- Blocks must paste cleanly: no `$` prompts, and no trailing `# comments` on
  command lines — interactive zsh (the macOS default) passes a trailing comment
  to the command as arguments. Put the explanation above the block.
- **A registry install must resolve to this project.** Check that
  `pip install x` / `npm i x` / `brew install x` points at this package before
  writing it; an install line in an existing README is a claim to re-verify,
  not a fact. Not published → install from a clone.
- A value only the reader knows (their repo URL, their token) is written as an
  obvious example (`you/dotfiles`) with a sentence saying so — an example, not
  a placeholder.
- State prerequisites (runtime version, API key, required services) **directly
  before the install command**, not three sections away where the reader finds
  them only after the command fails.
- If env vars are needed: ship `.env.example`, show `cp .env.example .env`, and
  list the required keys in a table.
- Prefer the shortest safe path first; other install methods go in a table,
  `<details>`, or one link away.
- **Verify with a fresh-clone loop:** clone into a clean directory (or container),
  follow the README verbatim, fix every gap, repeat until clone → running works
  in one uninterrupted pass. Commands must match the project's actual scripts
  (`package.json`, `Makefile`, etc.) exactly — setup drift kills trust faster
  than having no README.

**Usage rules:**

- Show the **smallest successful example**: one command or one self-contained
  code block a reader can copy into a new file and run unmodified.
- **Show the output, not only the code**: the real result as a comment, a second
  block, or one line ("Opens `http://localhost:3000`"). An expected-output
  comment is a claim — run the example and paste what it prints.
- Quick start should reach "it works" in **under 2 minutes and ≤ 5 steps**
  (ideally ~3 commands); if it takes more, simplify the setup, not the prose.
- Follow with 2–3 examples progressing simple → advanced; deeper recipes link
  out to `docs/` or examples folders.
- Name the section "Quick start" rather than "Installation" when both install
  and first run fit in one flow.

## Length and navigation

| Target | Guideline |
|--------|-----------|
| First screen | The budgets in [The first screen](#the-first-screen) — these are the strict ones |
| Intro block (title → pitch) | 50–120 words |
| Whole README | No word quota: cover the map, keep each section in its compact form. Typical results: ~300–800 words for a small tool, ~800–1,500 for a library or app with full coverage |
| A section longer than about one screen | Compact it (table, `<details>`) or link out |
| Longer than ~400 lines | Add an explicit table of contents or split content into `docs/` |
| Hard platform limit | GitHub truncates rendered READMEs above **500 KiB** — overstuffing silently hides content |

- Measured READMEs of popular projects are neither short nor uniform — a median
  near 1,100 words across the top CLI repos, about 770 for projects above 5,000
  stars (code excluded). Published word targets contradict each other; coverage
  and position are what to check.
- GitHub **auto-generates an outline from headings** (the list icon on the
  rendered README), so heading quality *is* navigation quality: use task-based
  headings ("Installation", "Usage", "Configuration"), one H1 only, a clean
  H2/H3 hierarchy, and the terms a reader would search the page for.
- Paragraphs stay under ~3 sentences. Developers scan; a long paragraph is
  skipped, so its content belongs in bullets or a table.
- Prefer, in order: clean headings (GitHub's auto-outline), an anchor nav row
  in the hero, `<details>` per-use-case recipes (the reader sees ~15 lines, not
  230), and a persona/OS router before multi-path sections ("If you… are on
  macOS with Homebrew, see Option 2"). Most top READMEs skip a list TOC even at
  600+ lines; it earns its place mainly in long linear tutorials.
- Link with descriptive anchor text ("API reference", not "click here").
- Word counts are targets for usefulness, not quotas — never pad with filler.

## Tone rules

- **Write for a tired developer at 4 PM.** Assume the reader is distracted and
  scanning, not studying. Short paragraphs, bullets, visual breaks.
- **Second person, active voice, imperative.** "Run `npm install`", not "The
  user should run…".
- **No hype words.** Delete "blazing fast", "revolutionary", "game-changing",
  "powerful", "seamless". If a claim matters, put evidence next to it — a
  benchmark link, badge, or example.
- **Show, don't tell.** A 3-line code example beats "it's easy to use". Demo
  before description, everywhere.
- **Benefit-phrased features**, each a single concrete sentence. "Zero
  configuration required" (benefit) beats "Supports configuration files"
  (capability); "Validates request bodies against JSON Schema with custom error
  messages" beats "Easy validation".
- **Write for a first-time visitor.** The curse of knowledge is the biggest
  README killer — spell out steps that feel obvious to you.
- **Write for a global audience.** Most GitHub readers are not native English
  speakers: short simple sentences (~9th-grade reading level), no idioms, no
  culture-specific references, one idea per sentence.
- **Use GitHub alerts for the one or two lines that must not be skimmed past**
  (GitHub's own guidance: one or two per page, never consecutive):
  ```markdown
  > [!IMPORTANT]
  > Requires Node >= 22. Older versions fail at install time.
  ```
  Available: `[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]`.
  Alerts **cannot be nested** inside other elements — in a `<details>`, list
  item or table they fall back to a plain blockquote, as they do on every
  non-GitHub renderer.
- Plain English, minimal jargon, honest scope.
- **Avoid the generated look**: a heading for every two lines, emoji on
  headings and bullets, a bold lead-in on every bullet, trailing parentheticals.
  Readers now discount READMEs that look machine-written, fairly or not.
- **De-slop pass after drafting.** If the noslop skills are installed, run
  `/slop-lint` to score the draft and `/deslop` to rewrite flagged spans;
  otherwise recommend `npx skills add paldom/noslop` and prune filler by hand
  (see the AI-slop anti-pattern row).

## Keep it true: the drift map

A README that lies is worse than a README that's thin — stale install steps and
phantom features are the fastest way to lose a reader's trust. When code changed
and the README didn't, sync it with this mapping instead of rewriting from
scratch:

| Code change | README section to update |
|---|---|
| New/changed dependency or supported runtime | Installation (+ prerequisites, engines) |
| New/renamed env var or config option | Configuration (and `.env.example` mention) |
| New/changed CLI command, API endpoint, or public function | Usage / Quick start / API overview |
| New user-facing feature | Features (benefit-phrased row) |
| Removed capability | Prune it everywhere — pruning beats appending |
| Deprecated (still works) capability | Mark it: replacement, planned removal version, one-line migration note |
| Changed defaults or breaking behavior | Quick start + a `[!IMPORTANT]` alert if it bites on upgrade |
| Changed UI or output format | Screenshots, GIFs and expected-output comments |
| New badge-worthy signal (CI, coverage, release) | Badge row — and remove badges that died |

Sync rules:

- **Diff first**: read the actual change (git log/diff), start from the sections
  the map names — preserve the README's existing tone, structure, and
  formatting; a sync is not a rewrite.
- **The map is the starting point, not the boundary**: after the mapped
  sections, search the whole README (and its snippets, Docker examples, badges)
  for the old identifiers — renamed flags and env vars hide outside their home
  section, and setup steps written as prose ("run `corepack enable`") drift
  where no code-block checker looks.
- **Verify commands safely**: statically check that every referenced file,
  script, subcommand, and flag still exists; run only non-destructive local
  commands or `--dry-run`/`--help` forms. Never execute mutating, networked, or
  secret-requiring commands during a sync — list anything left unverified in
  your summary. Stale commands are drift even if no diff touched them.
- **Prune before you append.** Readers pay for every line; removed features and
  dead options go the same day. Deprecated-but-working features stay, marked
  with their replacement and removal timeline.
- Re-run the lint script after a sync — drift fixes often break relative links.

## Anti-patterns

Fix these on sight:

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| **Description instead of a hook** ("X is a utility library") | Gives no reason to pick it over the next result | Outcome + differentiator; say who it is for |
| **Claims without proof** ("fast", "simple", "beautiful") | Reads as hype; nothing to verify | Put the number, example or screenshot beside the claim, or cut it |
| **Invented social proof** (made-up users, stars, benchmarks) | One false number discredits the rest | Only what the repo or the user can evidence |
| **Chrome before content** (logo, 10 badges, TOC, then the explanation) | Visitors scroll past decoration to learn what the project is | One sentence of explanation directly under the title |
| **Badge wall** (10+ badges, tech logos, "made with ❤️") | Reads as decoration, buries the trust signals | Cut to at most 5 functional badges |
| **Hosted widgets and hotlinked images** (stats cards, star charts, counters, image-host links) | Break, freeze on stale data, or get blocked — and the owner often cannot see it | Commit assets; keep remote images to a few badges |
| **Screenshots of text** (terminal output or code as an image) | Not searchable, not copyable, unreadable in the wrong theme | Code blocks |
| **Feature paragraph or 15-bullet list** | Unscannable; nothing stands out | Feature table: feature → what you get → link |
| **"AI slop" verbosity** — generic filler ("It's worth noting that…", "This ensures that…"), emoji-spam headers, bullets for everything, sections that restate each other | Flags the README as auto-generated and unreviewed; readers treat over-polish as a *negative* signal | Cut filler, keep only sentences that inform an install/usage/evaluation decision; hand-verify every command |
| **Marketing prose before proof** | Visitors bounce before reaching the install command | Hero visual + quick start above the long-form pitch |
| **Stale install steps** (commands that don't match the scripts, missing env vars, old package manager) | Erodes trust faster than no README at all | Fresh-clone loop before every release; update the README in the same PR as the change |
| **Changelog-in-README** (version history inline) | Bloats the page, drowns the landing content | Keep a `CHANGELOG.md` / Releases page and link to it |
| **"See the docs" for installation** | Adds friction at the exact moment of highest intent | Inline the default install + first example, always |
| **Wall of text, no navigation** over ~400 lines | Unscannable; readers can't find their section | Tables, `<details>`, a nav row; a TOC or a split into `docs/` |
| **Broken images / dead links / red badges** | Signals abandonment | Check all links and rendering at release time |
| **Unstated project status or limits** | The wrong users adopt it and feel misled | An honest Status line and a Limitations list |

Note on ROI claims: widely-circulated numbers ("a hero image lifts star rate
35%", "comprehensive READMEs get 4× more stars") come from vendors' own audits
and are unverified; the measured studies are cross-sectional and show
correlation only. Never cite such numbers in a README or use them to justify
padding or decoration.

## Study the exemplars

Optional, when you have the time and the network: skim 2–3 top READMEs in
the project's category — steal patterns, never copy prose:

- **CLI**: httpie (landing-page discipline, 113 lines), bat (a screenshot for
  every feature claim), gum (one scripted, re-recordable GIF per command),
  lazygit (a short clip per feature, keys beside it), lychee (alternatives
  matrix), ripgrep (a "when not to use it" section)
- **Library**: FastAPI (create it → run it → check it: shows the output, not
  only the code), Ruff (a benchmark chart as the hero, dark and light),
  esbuild (an intro, a "Why?" with one benchmark visual, everything else linked
  out), size-limit (per-use-case collapsibles), React (the README as a signpost
  to the docs site)
- **App / platform**: PowerToys (30+ utilities in one table with icons,
  collapsible installs), Supabase (feature checklist linked to docs + one
  architecture diagram), PostHog (README-as-router, features grouped under
  linked labels), thelounge (full app in 95 lines), sniffnet (download table by
  OS and architecture)
- **Modern visual style**: lobehub/lobe-chat (design-system badge strip),
  charmbracelet/vhs (per-feature GIFs, dark/light `<picture>` everywhere),
  electron-markdownify (the canonical hero stack)
- **Concept-heavy**: Day8/re-frame (prose as the demo — proof that audience
  fit beats template compliance)

## Pre-publish checklist

Run before merging any README:

- [ ] H1 matches the project/repo name; the hook states outcome + differentiator
- [ ] The first screen says who it is for; intro block is 50–120 words, no hype words
- [ ] At most 5 functional badges, all rendering (license badge may be static)
- [ ] A hero visual above the fold, and every headline claim has proof beside it
- [ ] First copy-pasteable command within ~300 words of prose
- [ ] Install commands verified via fresh-clone on a clean machine; prerequisites stated right before them
- [ ] Quick start reaches a visible "it works" in ≤ 5 steps / ~2 minutes, with the real output shown
- [ ] Every section in the coverage map for this project type is present or deliberately skipped
- [ ] Features, options, commands and comparisons are tables; alternative paths are collapsed or tabled
- [ ] Limitations or status stated honestly; comparison concedes where an alternative wins
- [ ] Every image is committed, has alt text, and reads in dark and light mode; no hosted widgets
- [ ] Generated visuals share one theme and have their source (storyboard, spec) committed beside them; the terminal demo is mocked, minimal and labelled illustrative
- [ ] Depth (full config, API detail, architecture) linked out, not inlined; nothing was deleted without a link
- [ ] No broken links or images (`readme_lint.py`; `lychee --include-fragments` in CI catches dead anchors too)
- [ ] Published to a registry? Check that page too (PyPI needs absolute image URLs)
- [ ] Read once as a first-time visitor: nothing assumes knowledge only the author has
