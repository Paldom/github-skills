# README Templates: Library, CLI Tool, Web App

Three complete, copy-adapt README skeletons built to sell the project: hook,
proof, first command, then full coverage in compact form. Pick one, paste it,
replace every `<angle-bracket>` placeholder, then delete any section that does
not apply — never leave an empty stub heading in the final file.

## Contents

- [How to pick a template](#how-to-pick-a-template)
- [Rules that apply to every template](#rules-that-apply-to-every-template)
- [Template: library or package](#template-library-or-package)
- [Template: CLI tool](#template-cli-tool)
- [Template: web app](#template-web-app)
- [Table and diagram blocks](#table-and-diagram-blocks-copy-adapt)
- [Hero and polish blocks](#hero-and-polish-blocks-copy-adapt)
- [Post-paste checklist](#post-paste-checklist)

## How to pick a template

| Project type | Pick when | Hero visual | Emphasize | De-emphasize |
|---|---|---|---|---|
| **Library / package** | Code others import (npm, PyPI, crate, gem, SDK) | The smallest runnable example with its real output, right under the pitch | Install one-liner, why-over-alternatives, API surface, linked examples | Heavy visuals, roadmap prose |
| **CLI tool** | A binary or command users run in a terminal | Terminal GIF of one task, above Install | Copy-paste install per platform, real output, command table | Web-app-style screenshots |
| **Web app** | A hosted or self-hosted application with a UI | Screenshot of the best screen + live demo link, above everything else | Feature grid with screenshots, env-var table, how-it-works diagram | Deep API reference (link out instead) |

## Rules that apply to every template

- **The top block is fixed**: H1 matching the repo name → bold hook → nav row →
  up to 5 badges → hero visual → a pitch paragraph that says who it is for. A
  visitor must be able to answer "what is this, is it for me, why should I
  care, how do I try it" within the first screen.
- **Every selling line needs a source.** Hooks, comparison cells, benchmark
  numbers and adopter names come from the repo or the user. If a template row
  cannot be filled truthfully, delete the row — never invent the fact.
- **Tables for parallel facts** (features, commands, options, platforms,
  comparisons); `<details>` for alternative paths and long-tail detail; a
  Mermaid diagram for how it works. Prose is for the pitch and for
  explanations of at most three sentences.
- **Badges**: at most 5 trust signals (build, version, license, coverage).
  Leave out any you cannot build truthfully.
  Use the GitHub Actions workflow badge pattern
  `https://github.com/<owner>/<repo>/actions/workflows/<workflow>.yml/badge.svg`
  and a static shields.io license badge. Skip decorative badges.
- **Images**: only files that exist in the repo, linked by relative path, with
  alt text that says what the image shows. No image yet → delete the line and
  list the capture in your summary; never ship a broken image.
- **Headings are navigation**: GitHub auto-generates the README outline from
  headings, so keep them task-based ("Install", "Usage", "API") — never
  vague ("More info") — and free of emoji. Docs: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
- **Link out for depth**: full API reference, long guides, and process detail
  go to `docs/`, `examples/`, and community-health files (`CONTRIBUTING.md`,
  `SUPPORT.md`, `SECURITY.md`, `CHANGELOG.md`, `ROADMAP.md`, `LICENSE`). The
  footer is two short sections that link to them, not five stub headings.
- **Smallest success first**: every quick start shows the minimal command or
  code that produces a visible result, plus the real output.
- **Command blocks paste cleanly**: no `$` prompts and no trailing `# comments`
  on command lines — interactive zsh, the macOS default, passes a trailing
  comment to the command as arguments. Explain above the block instead.
- **Relative links**: use `../../discussions`, `../../issues`, `../../releases`
  so the README works in forks and clones without editing.
- **Tone**: second person, active voice, no hype adjectives. Prove claims with
  the demo, numbers, and examples instead of asserting them.

## Template: library or package

````markdown
# <project-name>

**<hook: the outcome and the differentiator in one sentence, with a true number if you have one>**

[Quick start](#quick-start) · [Why](#why-project-name) · [Features](#features) · [API](#api) · [Docs](<docs-url>)

[![CI](https://github.com/<owner>/<repo>/actions/workflows/<ci-workflow>.yml/badge.svg)](../../actions/workflows/<ci-workflow>.yml)
[![Version](https://img.shields.io/<registry>/v/<package>)](<registry-package-url>)
[![License](https://img.shields.io/badge/license-<MIT>-green)](LICENSE)

<project-name> is a <category, e.g. "validation library"> for <audience> who <situation or pain>. <what it does differently from the alternative they use today, in one sentence>.

## Quick start

Requires <runtime + version>.

```bash
<package-manager install command, e.g. pip install <package>>
```

```<language>
<smallest useful example — must run as-is after the install above>
```

```text
<the real output, pasted from a run>
```

## Why <project-name>

| | <project-name> | <alternative-one> | <alternative-two> |
|---|---|---|---|
| <criterion readers choose on> | <fact> | <fact> | <fact> |
| <criterion> | <fact> | <fact> | <fact> |
| <criterion where an alternative wins> | <fact> | <fact> | <fact> |

Choose <alternative-one> instead when <the situation it handles better>.

## Features

| Feature | What you get |
|---|---|
| **<feature>** | <the benefit in one concrete sentence> · [docs](<link>) |
| **<feature>** | <benefit> |
| **<feature — ecosystem fit, e.g. "Works with <framework>">** | <benefit> |

## Examples

```<language>
<the most common real task>
```

<details><summary><b><second task, e.g. "Streaming large inputs"></b></summary>

```<language>
<example>
```

</details>

More in [examples/](examples).

## API

| Entry point | Purpose |
|---|---|
| `<primaryFunction(...)>` | <one line> |
| `<secondaryFunction(...)>` | <one line> |
| `<configObject>` | <one line> |

Full reference: [docs/api.md](docs/api.md)

## Limitations

- <what it deliberately does not do> — use <alternative> for that.
- <what is not supported or not verified yet>.

## Contributing

Issues and pull requests are welcome — start with [CONTRIBUTING.md](CONTRIBUTING.md). Questions go to [Discussions](../../discussions).

[Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Security](SECURITY.md)

## License

<MIT> — see [LICENSE](LICENSE).
````

No well-known alternative? Replace the comparison table with three bullets,
each a concrete reason backed by a number, an example, or a link.

## Template: CLI tool

````markdown
# <project-name>

**<hook: what it does from the terminal and why that is better, in one sentence>**

[Install](#install) · [Usage](#usage) · [Commands](#commands) · [Configuration](#configuration) · [Docs](<docs-url>)

[![CI](https://github.com/<owner>/<repo>/actions/workflows/<ci-workflow>.yml/badge.svg)](../../actions/workflows/<ci-workflow>.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>)](../../releases)
[![License](https://img.shields.io/badge/license-<MIT>-green)](LICENSE)

![<what the demo shows, e.g. "tool syncing two folders and printing a summary">](docs/demo/demo.gif)

<sub>Illustrative session, compiled from <a href="docs/demo/demo.json">docs/demo/demo.json</a>.</sub>

<project-name> is a command-line tool for <audience> who <situation or pain>. <the differentiator in one sentence>.

## Install

```bash
<recommended install command, e.g. brew install <tool>>
```

| Platform | Command |
|---|---|
| macOS | `<brew install tool>` |
| Linux | `<package-manager install tool>` |
| Windows | `<winget install tool>` |
| Any | Prebuilt binaries on [Releases](../../releases) · [build from source](docs/install.md) |

## Usage

```bash
<tool> <most-common-subcommand> <typical-args>
```

```text
<the real output, pasted from a run>
```

<what the next example does, in one line>:

```bash
<tool> <example-two>
```

## Features

| Feature | What you get |
|---|---|
| **<feature>** | <the benefit in one concrete sentence> |
| **<feature>** | <benefit> |
| **<feature>** | <benefit> |

## Commands

| Command | What it does |
|---|---|
| `<init>` | <one-line purpose> |
| `<sync>` | <one-line purpose> |
| `<report>` | <one-line purpose> |

Run `<tool> --help` for every flag · full reference: [docs/commands.md](docs/commands.md)

## Configuration

| Setting | Default | Effect |
|---|---|---|
| `<--flag>` / `<TOOL_ENV_VAR>` | `<value>` | <one line> |
| `<--flag>` / `<TOOL_ENV_VAR>` | `<value>` | <one line> |

Config file: `<~/.config/tool/config.toml>` · exit codes: `0` success, `1` <failure meaning>, `2` usage error · details: [docs/configuration.md](docs/configuration.md)

## FAQ

<details><summary><b><the question everyone asks, e.g. "Does it work over SSH?"></b></summary>

<two-line answer with a link>

</details>

## Limitations

- <what it deliberately does not do> — use <alternative> for that.
- <what is not supported or not verified yet>.

## Contributing

Issues and pull requests are welcome — start with [CONTRIBUTING.md](CONTRIBUTING.md). Questions go to [Discussions](../../discussions).

[Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Security](SECURITY.md)

## License

<MIT> — see [LICENSE](LICENSE).
````

Features that have their own screenshot or clip: put it under a `###` per
feature instead of a table row, one visual each.

## Template: web app

````markdown
# <project-name>

**<hook: the outcome for the user and the differentiator, in one sentence>**

[Live demo](https://<demo.example.com>) · [Features](#features) · [Self-hosting](#self-hosting) · [Docs](https://<docs.example.com>)

[![CI](https://github.com/<owner>/<repo>/actions/workflows/<ci-workflow>.yml/badge.svg)](../../actions/workflows/<ci-workflow>.yml)
[![Release](https://img.shields.io/github/v/release/<owner>/<repo>)](../../releases)
[![License](https://img.shields.io/badge/license-<MIT>-green)](LICENSE)

![<what the screenshot shows, e.g. "dashboard with three connected data sources">](docs/assets/<screenshot>.png)

<project-name> is a <category, e.g. "self-hosted dashboard"> for <audience> who <situation or pain>. <positioning, e.g. "An open-source alternative to <product> that runs on your own server">.

## Features

<table>
  <tr>
    <td width="50%"><img src="docs/assets/<feature-one>.png" alt="<what it shows>"><br><b><feature one></b><br><the benefit in one sentence></td>
    <td width="50%"><img src="docs/assets/<feature-two>.png" alt="<what it shows>"><br><b><feature two></b><br><the benefit in one sentence></td>
  </tr>
</table>

| Also included | What you get |
|---|---|
| **<feature>** | <benefit> |
| **<feature>** | <benefit> |

## Try it

The hosted demo at [<demo.example.com>](https://<demo.example.com>) needs no account. To run it locally in one command:

```bash
docker run -p <port>:<port> <image>
```

Open `http://localhost:<port>` — you should see <expected first screen>.

## Self-hosting

Requires <runtime + version> and <database or external service>.

```bash
git clone https://github.com/<owner>/<repo>.git
cd <repo>
cp .env.example .env
<install command>
<dev command>
```

| Variable | Required | What it sets |
|---|---|---|
| `<APP_URL>` | yes | <one line> |
| `<DATABASE_URL>` | yes | <one line> |
| `<SECRET_KEY>` | yes | <one line> |

All options: [docs/configuration.md](docs/configuration.md) · deploying: [docs/deployment.md](docs/deployment.md)

## How it works

```mermaid
flowchart LR
    U[Browser] --> W[<web app>] --> A[<API>] --> D[(<database>)]
```

<two or three sentences: what each part does and where the user's data lives>. Stack: <frontend> · <backend> · <data store>.

## FAQ

<details><summary><b><the question everyone asks, e.g. "Can I use my existing database?"></b></summary>

<two-line answer with a link>

</details>

## Limitations

- <what it deliberately does not do> — use <alternative> for that.
- <what is not supported or not verified yet>.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Questions: [Discussions](../../discussions) · bugs: [Issues](../../issues) · vulnerabilities: [SECURITY.md](SECURITY.md)

[Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

## License

<MIT> — see [LICENSE](LICENSE).
````

No hosted demo or image? Delete "Try it" and make the first block of
"Self-hosting" the quick start.

## Table and diagram blocks (copy-adapt)

The devices that keep a README complete and compact. Each replaces a paragraph
or a long list.

### Feature table

```markdown
| Feature | What you get |
|---|---|
| **Typed results** | Every row comes back as a dataclass, so your editor completes field names · [docs](docs/typing.md) |
| **Streaming** | Reads 10 GB files in constant memory |
```

One row per feature, benefit phrased as a fact, a link when depth exists.
Three features or fewer: use bullets. More than ~8: group them under bold
category rows or split by audience. An icon column (one emoji per row, one
consistent set) is optional.

### Comparison table

```markdown
| | thistool | alternative-a | alternative-b |
|---|---|---|---|
| Install size | 4 MB | 120 MB | 35 MB |
| Works offline | yes | no | yes |
| Plugin ecosystem | none yet | 300+ plugins | 40 plugins |

Choose alternative-a instead when you depend on its plugins.
```

Only criteria a reader actually chooses on; every cell a checkable fact; at
least one row or line where an alternative wins. At most ~5 rows × 4 columns —
a full matrix goes to `docs/comparison.md`.

### Fit check (who it is for, and who it is not)

```markdown
| Use it when | Look elsewhere when |
|---|---|
| You sync dotfiles across 2–10 personal machines | You manage a fleet — use a configuration-management tool |
| You want plain files in a Git repo | You need secrets management built in |
```

### Install or download by platform

```markdown
| Platform | Command |
|---|---|
| macOS | `brew install thistool` |
| Debian / Ubuntu | `sudo apt install thistool` |
| Windows | `winget install thistool` |
```

A table cell cannot contain an unescaped `|` — write `\|`, even inside
backticks. A path that needs several steps goes in a `<details>` block instead
(see below), with one path flagged "(Recommended)".

### Screenshot grid

```html
<table>
  <tr>
    <td width="50%"><img src="docs/assets/editor.png" alt="Editor with live preview"><br><b>Live preview</b><br>See the rendered page while you type.</td>
    <td width="50%"><img src="docs/assets/search.png" alt="Search results across three notebooks"><br><b>Search everything</b><br>One box searches every notebook.</td>
  </tr>
</table>
```

Two or three per row, one idea per image, a caption under each. Markdown does
not render inside the cells — use `<b>` and `<br>`.

### How it works (Mermaid)

````markdown
```mermaid
flowchart LR
    A[Your repo] --> B[Scanner] --> C{Drift?}
    C -- yes --> D[Fail CI with a diff]
    C -- no --> E[Pass]
```
````

At most 12 nodes; quote labels that contain `( ) | :`. Follow it with two or
three sentences, not a wall. It renders on github.com only — other renderers
show the source.

### Mocked terminal demo and compiled illustration (one theme)

````markdown
<p align="center">
  <img src="docs/assets/<how-it-works>.png" alt="<the takeaway, then what the diagram shows>" width="100%">
</p>

![<what the session shows, e.g. "agent loading the skill and rendering a clip">](docs/demo/demo.gif)

<sub>Illustrative session, compiled from <a href="docs/demo/demo.json">docs/demo/demo.json</a> — nothing was executed.</sub>
````

Both are rendered in the same theme (`studio` by default; the palette and the
render command are in the playbook's "Make the visuals"). Only one of them
moves. Keep the source (`.spec.json`, `.json`) beside the asset so it can be
regenerated; a mocked session always says it is illustrative.

### FAQ entry

```html
<details><summary><b>Does it work on Windows?</b></summary>

Yes, on Windows 10 and later through `winget`. WSL is not required — see [docs/windows.md](docs/windows.md).

</details>
```

At most five. Do not put GitHub alerts (`> [!NOTE]`) inside `<details>`, lists
or tables: alerts cannot be nested and fall back to a plain blockquote.

## Hero and polish blocks (copy-adapt)

Markup patterns lifted from the best READMEs on GitHub (httpie, fiber,
thelounge, electron-markdownify, lobe-chat, size-limit, radioactive-state,
nerd-fonts, charmbracelet). All use GitHub's sanitized HTML subset — they
render on github.com, in forks, and in clones. Use them to upgrade a
template's top block; skip them for tiny utilities where a plain H1 reads
cleaner.

### The centered hero stack (the most-copied header on GitHub)

```html
<h1 align="center">
  <br>
  <a href="https://project-site"><img src="docs/assets/logo.png" alt="ProjectName" width="200"></a>
  <br>
  ProjectName
  <br>
</h1>

<h4 align="center">One-line value proposition, with one <a href="https://key-tech">key link</a>.</h4>

<p align="center">
  <a href="#quick-start">Quick start</a> •
  <a href="#features">Features</a> •
  <a href="#documentation">Documentation</a> •
  <a href="#license">License</a>
</p>
```

Compact three-line variant (full app in a 95-line README):

```html
<h1 align="center"><img width="300" alt="ProjectName" src="docs/assets/logo.svg"></h1>
<h3 align="center">One-line value proposition</h3>
<p align="center"><strong>
  <a href="https://example.com/">Website</a> •
  <a href="https://example.com/docs">Docs</a> •
  <a href="https://demo.example.com/">Demo</a>
</strong></p>
```

### Dark/light adaptive images

The only reliable dark-mode mechanism — use it for the logo and any chart
whose colors break on one background:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img height="125" alt="ProjectName" src="docs/assets/logo.svg">
</picture>
```

### Design-system badge strip

One shields style + one `labelColor` across every badge makes the row read as
brand. Keep the URL definitions in a link group at the file bottom:

```markdown
<p align="center">

[![][release-shield]][release-link] [![][ci-shield]][ci-link] [![][license-shield]][license-link]

</p>

<!-- LINK GROUP — keep at file bottom -->
[release-shield]: https://img.shields.io/github/v/release/OWNER/REPO?labelColor=black&style=flat-square&logo=github
[release-link]: ../../releases
[ci-shield]: https://img.shields.io/github/actions/workflow/status/OWNER/REPO/ci.yml?labelColor=black&style=flat-square
[ci-link]: ../../actions/workflows/ci.yml
[license-shield]: https://img.shields.io/badge/license-MIT-white?labelColor=black&style=flat-square
[license-link]: LICENSE
```

### Right-floated logo (zero-ceremony alternative)

```html
# ProjectName

<img src="docs/assets/logo.svg" align="right" alt="ProjectName logo" width="120">

ProjectName is a … (the intro paragraph wraps around the logo)
```

### Per-use-case collapsible recipes

The reader picks their scenario and sees ~15 lines instead of 200. The blank
line after `</summary>` is required for markdown to render inside:

```html
<details><summary><b>Using with Webpack</b></summary>

1. Install the plugin: `npm i -D tool-webpack`
2. Add it to `webpack.config.js`: …

</details>
```

### GIF-inside-summary example gallery

Collapsed examples that still show a moving preview:

```html
<details>
<summary><strong>Counter app</strong>
<p align="center"><img align="center" src="docs/assets/counter.gif" width="450" alt="Counter demo"></p>
</summary>

[Live demo](https://codesandbox.io/s/xxxx)

```jsx
const increment = () => state.count++;
```

</details>
```

### Persona router before multi-path sections

Route by the reader's situation before showing any path in full:

```markdown
_If you…_

- want the **quickest install**, run the one-liner below
- are on **macOS** with **Homebrew**, see [Homebrew](#homebrew)
- deploy with **Docker**, see [Docker](#docker)
```

### One-click deploy button (web apps)

```markdown
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2FOWNER%2FREPO&env=REQUIRED_KEY)
```

### Back-to-top links (long READMEs only)

```html
<a id="readme-top"></a>          <!-- first line of the README -->

<p align="right">(<a href="#readme-top">back to top</a>)</p>   <!-- after long sections -->
```

Rules of use: pick the hero variant that matches the project's visual identity
(no logo → plain H1 or the emoji/text-only route); keep ONE style per README —
mixing centered-hero and floated-logo reads as patchwork; every nav-row link
must point at a section or site that exists.

## Post-paste checklist

Verify before committing:

- [ ] No `<angle-bracket>` placeholders remain (`grep -n '<[a-z]' README.md` and inspect hits)
- [ ] H1 matches the repository name; the hook states outcome + differentiator; the pitch says who it is for
- [ ] At most 5 badges, all rendering (CI workflow file name in the badge URL exists)
- [ ] Hero visual filled per type: code with real output (library), terminal GIF (CLI), screenshot + live link (web app) — or the line deleted and the capture listed in the summary
- [ ] Every image file exists, has alt text, and no image is hotlinked
- [ ] Install commands verified on a clean environment; the shown output is pasted from a real run
- [ ] Every comparison cell, number and adopter name has a source; rows that could not be filled were deleted
- [ ] Every linked file exists (`CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `LICENSE`, `docs/`, `examples/`) or the link is removed
- [ ] Sections that do not apply were deleted, not left empty
