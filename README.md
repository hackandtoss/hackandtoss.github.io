# hackandtoss.github.io

Personal portfolio, open-source contribution tracker, resume, and cybersecurity research blog hosted on GitHub Pages at [hackandtoss.github.io](https://hackandtoss.github.io).

## Overview

This repository powers a multi-page Jekyll site with:

- Shared Jekyll layouts (`default` and `post`) and reusable includes (`head`, `navbar`, `footer`)
- Light/dark theme toggle persisted in `localStorage`
- Data-driven Open-Source Contributions (`_data/opensource.yml`), Projects (`_data/projects.yml`), and Resources (`_data/resources.yml`)
- Technical blog collection (`_blog/`) with category filtering and auto-generated table of contents
- Interactive resume and Mead Fermentation Tracker with PDF export

## Tech Stack

| Layer | Technology |
| --- | --- |
| Site generator | Jekyll (GitHub Pages compatible) |
| Structure | HTML with Liquid templates & YAML data |
| Styling | Bootstrap 5.3 + custom CSS |
| Font | JetBrains Mono |
| Icons | Font Awesome 6 |
| Scripts | jQuery 3.6 + vanilla JS |
| PDF export | jsPDF + jspdf-autotable |

## Project Structure

```text
hackandtoss.github.io/
|-- _config.yml
|-- _blog/
|   |-- beyond-the-prompt-ai-security-graphs.md
|   `-- welcome.md
|-- _data/
|   |-- opensource.yml
|   |-- projects.yml
|   `-- resources.yml
|-- _includes/
|   |-- footer.html
|   |-- head.html
|   `-- navbar.html
|-- _layouts/
|   |-- default.html
|   `-- post.html
|-- assets/
|-- css/
|   `-- style.css
|-- js/
|   |-- blog.js
|   |-- meadScript.js
|   `-- script.js
|-- blog.html
|-- index.html
|-- mead_tracker.html
|-- projects.html
|-- resources.html
`-- resume.html
```

## Running Locally & Linting

Build and preview with Jekyll:

```powershell
bundle exec jekyll build
bundle exec jekyll serve
```

Validate generated HTML and JS syntax:

```powershell
npx --yes html-validate _site/*.html _site/blog/*/*.html
node --check js/script.js
node --check js/blog.js
node --check js/meadScript.js
```

Run the local Unicode cleanup audit (`.local/` is gitignored):

```powershell
powershell -ExecutionPolicy Bypass -File .\.local\normalize-unicode.ps1
```

## Deployment & Auto-Sync

Deployed automatically via GitHub Pages from the `main` branch.

A scheduled GitHub Action (`.github/workflows/sync-opensource.yml`) runs `scripts/sync_opensource.py` daily (or on demand via **Run workflow**) to pull newly merged upstream pull requests into `_data/opensource.yml`, preserve any custom summaries, and trigger a Pages rebuild when changes are detected.
