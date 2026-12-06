---
type: note
title: Welcome
tags:
  - sailors-of-the-stars/Flow/Index
---

# Sailors of the Stars

Vault reorganized 2026-09-12 onto the No Boilerplate *Writers* vault structure, with the
folder contract the **Storyline** plugin actually expects.

## Where things live

| Folder | What it holds | Storyline calls it |
|---|---|---|
| `StoryLine/sailors-of-the-stars/Scenes/Act N/` | Scene pages, `NN-NN Title.md` | scene folder |
| `StoryLine/sailors-of-the-stars/SceneNotes/` | One notes file per scene | scene notes |
| `StoryLine/sailors-of-the-stars/Codex/Characters/` | Character sheets | codex characters |
| `StoryLine/sailors-of-the-stars/Codex/Locations/` | Places | codex locations |
| `StoryLine/sailors-of-the-stars/Codex/Factions/` | Factions (custom category) | codex |
| `StoryLine/sailors-of-the-stars/Research/` | World Bible, Techno-Puritanism, magic | research |
| `StoryLine/sailors-of-the-stars/Notes/` | Plot outline, TODO, `#sailors-of-the-stars/Flow/Fleeting` ideas | notes |
| `StoryLine/sailors-of-the-stars/Archive/` | Superseded session logs | archive |
| `templates/` | Scene / Character / Location / Research / Fleeting | — |

These paths are **not** a style preference. Storyline derives every one of them
from the project file's location, so renaming a folder disconnects that view.

## First run

1. Open this folder as a vault.
2. Settings → Community plugins → enable **Storyline**.
3. Storyline settings → root `StoryLine`, active project
   `StoryLine/sailors-of-the-stars/sailors-of-the-stars.md`. (Already written to `data.json`.)
4. Codex → Add category → **Factions**, folder `Codex/Factions`.
5. `ctrl-p` → *Storyline: Open Storyline view*. Scenes appear in reading order.

## Conventions carried over from No Boilerplate

- **Links, not folders.** Folders exist only where Storyline requires them.
- **Tags for type**, filenames for identity: `#sailors-of-the-stars/Flow/Fleeting` for raw ideas,
  `#sailors-of-the-stars/Flow/Outline` for plot pages, `#sailors-of-the-stars/Flow/Archive` for superseded material.
- **Ideas are fleeting notes.** Process them into locked canon on a codex or
  research page, or delete them. Don't let `Notes/` become a second bible.
- **Plain text, one idea per page.** High cohesion, low coupling.

## Guides

[[Vault Contract]] is the maintenance contract. Guides: [[Vault Structure]] · [[Adding a Scene]] · [[Codex Entries]] · [[Canon Locks and Open Names]] · [[Notes, Ideas and the FLAP Loop]] · [[Tag Scheme]] · [[Storyline Field Reference]] · [[Working With AI Assistants]] · [[Export and Publish]]

Related: [[Scene Index]] · [[sailors-of-the-stars|Sailors of the Stars]] · [[Characters]] · [[World Bible]] · [[TODO]]
