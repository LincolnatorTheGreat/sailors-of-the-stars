---
type: note
title: Storyline Field Reference
created: 2026-09-12
modified: 2026-09-29
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Storyline Field Reference

Frontmatter Storyline actually reads. Anything else is inert and safe to add.

## Scene

| Field | Notes |
|---|---|
| `type: scene` | Required. Without it the file is invisible. |
| `title` | Display name; drives the filename on rename. |
| `sequence` | Position **within the act**, from 1 in every act (locked — 2026-09-29; CO-40). Whole numbers only. Changed only by `Tools/scenetool`. ~~Decimals allowed; continuous across acts~~ — superseded — CO-40. |
| `act` | Book number. Move a scene between acts with `Tools/scenetool move <scene> --act N`, never by editing this field. |
| `chapter` | Equals `sequence` (one scene per chapter). Set by `Tools/scenetool`. |
| `status` | `idea` / `draft` / `revised` / `final`. Colours the board. |
| `pov` | Wikilink to a character. **Required** on new scenes (CO-38 protocol); being backfilled on migrated scenes. |
| `synopsis` | One line. Shows on corkboard cards. |
| `characters` | List of wikilinks. Builds the character→scene index. |
| `location` | Wikilink to a `Codex/Locations` page. Drives timeline swimlanes. |
| `notesFile` | Vault-relative path into `SceneNotes/`. |
| `scene_blocking` | Custom textarea field ("scene blocking", `System/field-templates.json`). Blocking lives in the notes file; leave empty unless Lincoln says otherwise. |
| `tags` | Plot threads only: `sailors-of-the-stars/Plot/<Thread>` ([[Plot Threads]]). Read by the Plotline board. |
| `wordcount` | Maintained by the plugin; do not hand-edit. |

Non-standard fields used here: `sourceNote` records which sheet a migrated beat
came from. Storyline ignores it; the backlink is useful.

## Character

`type: character` (required), `name` (required), `group`, `aliases`, `image`,
`gallery`. `image` and `gallery[].path` are **vault-relative paths**, not
wikilinks.

## Location / Research / Codex / Note

- `type: location` + `name`
- `type: research` + `title`, `researchType`, optional `sourceUrl`, `tags`
- `type: codex` + `codexCategory` (must match a registered custom category)
- `type: note` + `title`

## Project

`type: storyline` + `title`, `created`, `language`. The file must sit at
`<folder>/<same name>.md`.

## Settings worth knowing

In `.obsidian/plugins/storyline/data.json`:
`storyLineRoot`, `activeProjectFile`, `writeFieldsAsWikilinks`,
`excludeCommentsFromWordcount`, `enablePlotHoleDetection`, `projectWordGoal`.
`System/*.json` is plugin state — board positions, stats, tag colours. Never
hand-edit; it is regenerated.

Related: [[Adding a Scene]] · [[Codex Entries]] · [[Vault Structure]]
