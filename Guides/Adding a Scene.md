---
type: note
title: Adding a Scene
created: 2026-09-12
modified: 2026-09-29
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Adding a Scene

A scene is **something that happens on the page**. Standing truth about a person
is a codex entry, not a scene. Backstory that will never be dramatised stays on
the codex entry too — see the "not extracted" list in the migration report.

## Protocol for assistants and change orders (locked — 2026-09-29; revised — CO-38)

*Locked — 2026-09-29 (Lincoln).* A new scene is delivered as **two files, both in `SceneNotes/`**. **Never create files in `Scenes/`, and never set `sequence`, `act` or `chapter` by hand.** Placement is done by **`Tools/scenetool insert "<Title>" --act N --after <scene>`** once Lincoln gives the position; it moves the stub into `Scenes/Act N/`, adds the placement frontmatter, renumbers the act and rewrites the links (CO-40). ~~Lincoln converts and places the scene himself in Obsidian~~ — superseded — CO-40, 2026-09-29.

### 1. The notes file — `SceneNotes/<Title> - Notes.md`

Blocking and beats. **The first note of the body states the intended scene position** (e.g. "Book I, Act 1 — after [[01-40 Circuits, Telegraph, Heliograph]], before [[01-42 Electrochemistry]]"), **not the filename**.

### 2. The stub scene file — `SceneNotes/<Title> - scene.md`

The scene page-to-be, with **every custom field filled**:

| Field | Rule |
|---|---|
| `type` | `scene` |
| `title` | The working title (no position, no number). |
| `status` | `idea` |
| `pov` | Wikilink to the POV character's sheet. **If the POV character has no sheet, create one** (a named character: `Codex/Characters/<Name>.md`; a deliberately unnamed one: a descriptive sheet, e.g. `The House Smith.md` — never invent a name). |
| `characters` | List of wikilinks to **every character on the page**. Create missing sheets as above. |
| `location` | Wikilink to a `Codex/Locations/` page. **If none fits, create a location stub** (`type: location`, `name`). |
| `synopsis` | One line. |
| `notesFile` | `StoryLine/sailors-of-the-stars/SceneNotes/<Title> - Notes.md` |
| `sourceNote` | The page the beats came from (usually `"[[Book I Outline]]"` or the CO's canon page). |
| `created` / `modified` | Today. |
| `tags` | **Plot threads only**: `sailors-of-the-stars/Plot/<Thread>` for every thread in [[Plot Threads]] the scene moves. No facet tags on scenes ([[Tag Scheme]]). |

Body: the scene-notes callout linking the notes file; a POV callout; the beat-notes callout (short); a one-line summary; `---`; `## Draft`.

### 3. Existing scenes

**Whenever a change order touches a scene's blocking, it also fills that scene page's empty custom fields** (`pov`, `characters`, `location`, `synopsis`) by the same rules — creating missing character or location sheets as needed.

## The fastest way

`ctrl-p` → *Storyline: New scene*. It writes the frontmatter, files the page
under the right `Act N/` folder and names it. Prefer this to hand-creating files.

## Doing it by hand

1. Copy `templates/Scene.md`.
2. Filename: `AA-SS Title.md` — zero-padded act, then sequence.
   `01-09 The Courtyard Bolt.md`. Storyline parses this with
   `/^([^\s/-]+)-(\d+(?:\.\d+)?)\s/`.
3. Save under `Scenes/Act N/`.
4. Create the matching empty `SceneNotes/Title - Notes.md` and point
   `notesFile:` at it.

## Numbering

*Locked — 2026-09-29 (Lincoln; CO-40).* **Every act numbers its scenes from 1.** `sequence` = `chapter` = the scene's position in its act, and the filename is `AA-SS <name>.md` in `Scenes/Act N/`. Book II starts at Act 2, scene 1. **All reordering, insertion and renumbering goes through `Tools/scenetool`**, which renames the files and rewrites every link in one step. See [[Working With AI Assistants#Reordering and inserting scenes — scenetool (locked — 2026-09-29; CO-40)|Working With AI Assistants § scenetool]].

~~`sequence` is continuous across the whole project (1–50 at time of writing), not restarted per act. To insert between 9 and 10, use `9.5` — Storyline accepts a decimal and the filename pattern allows it. Renumber in bulk only via the Storyline view, never by hand across files.~~ — superseded — CO-40, 2026-09-29 (per-act numbering; no decimals; the Storyline view is unusable on mobile).

~~Change `act:` and Storyline **moves the file itself** into the new `Act N/` folder and rewrites the filename prefix. Do not also move it manually.~~ — superseded — CO-40: move a scene between acts with `Tools/scenetool move <scene> --act N`.

## Body shape

Scenes migrated from character sheets look like this, and new ones should match:

```
> [!NOTE] Beat notes — moved here from [[Character]] § Section
> Locked canon, not prose.

<the locked beat text>

---

## Draft

<the actual prose>
```

Keep the beat notes above the rule. `excludeCommentsFromWordcount` is on, but the
callout still counts, so treat the wordcount as approximate until the draft
dominates.

## Statuses

`idea` → `draft` → `revised` → `final`. Everything migrated is `idea`. The
corkboard and kanban colour by status, so keeping these honest is what makes the
board useful.

Related: [[Storyline Field Reference]] · [[Scene Index]] · [[Codex Entries]]
