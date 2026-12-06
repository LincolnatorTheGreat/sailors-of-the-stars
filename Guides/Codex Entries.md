---
type: note
title: Codex Entries
created: 2026-09-12
modified: 2026-09-12
tags:
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Flow/Guide
---

# Codex Entries

## Characters

`Codex/Characters/`, flat, one page each, `type: character`.

The old `AIs/ Antagonists/ Away_Team/ Command/ Locals/ Shipboard/` split is now a
`group:` property. Filter on it; do not recreate the folders — Storyline only
looks one level into the character folder for its codex list.

Required: `type`, `name`. Useful: `group`, `aliases`, `image`, `gallery`.
`image:` takes a **vault-relative path**, not a wikilink:
`StoryLine/sailors-of-the-stars/Images/willow.jpg`.

A character page holds standing truth: what they are, want, wound, appearance,
relationships, and locked backstory. It holds **pointers** to their scenes, not
the scenes themselves:

```
## Bat crossing (locked — 2026-09-11)

Moved to scene → [[06-03 Bat Crossing]]
```

Storyline's character detail view builds the scene list from the `characters:`
field on scene pages, so the pointer is for humans reading the sheet.

## Locations

`Codex/Locations/`, `type: location`. Six successor-state pages
([[Aurelia]] · [[Occidens]] · [[Severiana]] · [[Scaevolana]] · [[Mediterranea]] ·
[[Oriens]]) were filled under CO-18; other stubs still need filling from
[[Geography]] / state pages. Scene `location:` fields should be wikilinks to these.

## Factions

`Codex/Factions/`, `type: codex` plus `codexCategory: factions`. This is a
**custom category** — it must be registered once in Storyline settings
(Codex → Add category → Factions → folder `Codex/Factions`) or the pages are
invisible to the codex view even though the files are correct.

## Research

`Research/`, `type: research`. The World Bible, Techno-Puritanism, the magic
traditions, geography, genealogy. Rules and setting, not people.

`Research/` is allowed subfolders (`Magical_Traditions/`) — Storyline treats
research as a tree.

## Which one is it?

- A person, place or organisation → Codex.
- A rule the world obeys → Research.
- A thing that happens → Scene.
- A thing I have not decided → Note, tagged `#fleeting`.

Related: [[Vault Contract]] · [[Canon Locks and Open Names]] · [[Adding a Scene]]
