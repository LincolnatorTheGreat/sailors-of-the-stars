---
type: note
title: Export and Publish
created: 2026-09-12
modified: 2026-09-12
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Export and Publish

## Manuscript export

`ctrl-p` → *Enhancing Export: Export to*. Formats include PDF, Word, ePub and
anything else pandoc reaches.

Templates live in
`.obsidian/plugins/obsidian-enhancing-export/textemplate/`:

- `book.tex` — adapted from pandoc-novel. The one to use for manuscript.
- `dissertation.tex`, `neurips.tex` — carried over, not relevant here.

Drop more templates from pandoc-templates.org into that folder and they appear in
the export list.

**Pandoc dislikes emoji and exotic unicode.** Keep the manuscript plain. Note
that this vault legitimately contains 金淑, *Astrassil*, II'reb'uss and em-dashes;
those are fine. Decorative symbols are not.

## What to export

Scene files contain beat-note callouts above a `---` and the prose below a
`## Draft` heading. A straight export of a scene folder will include the beat
notes. Before a real manuscript export, either strip the callouts or export only
the draft sections. Storyline's own compile/export is act- and status-aware and
is the better route once scenes reach `draft`.

## Storyline's own export

Storyline can export to docx and pdf with its own settings block in
`data.json` (`docxSettings`, `pdfSettings`) — A4, Calibri 11 by default.
It respects scene order and act grouping, which Enhancing Export does not.

## Backups

The vault is a git repo (`git-vault-sync` plugin is installed). Commit before any
structural change. `System/*.json` and `.obsidian/workspace.json` churn
constantly; check `.gitignore` before complaining about noise.

Related: [[Vault Contract]] · [[Vault Structure]]
