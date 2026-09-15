---
type: note
title: README
aliases:
  - README
  - Vault README
created: 2026-09-12
modified: 2026-09-15
tags:
  - sailors-of-the-stars/Book/Endgame
  - sailors-of-the-stars/Book/I
  - sailors-of-the-stars/Book/II
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Canon/Open
  - sailors-of-the-stars/Flow/Index
  - sailors-of-the-stars/Flow/Meta
---

# Sailors of the Stars — vault contract

**Read this before editing anything. This page is binding on me and on any AI
assistant working in the vault.** Human landing page: [[Welcome]]. Reading order:
[[Scene Index]]. Story index: [[Sailors of the Stars]].

Restructured 2026-09-12 onto the No Boilerplate *Writers* vault layout and the
folder contract the **Storyline** plugin requires.

---

## 1. The structure is not decorative

Storyline does not read folder names from settings. It derives every path from
where the project file sits:

```
StoryLine/Sailors of the Stars/
├── Sailors of the Stars.md   ← project file; everything below is derived from it
├── Scenes/Act N/             ← scene pages, "AA-SS Title.md"
├── SceneNotes/               ← one notes file per scene
├── Codex/Characters/         ← character sheets
├── Codex/Locations/          ← places
├── Codex/Factions/           ← custom codex category
├── Research/                 ← World Bible, Techno-Puritanism, magic traditions
├── Notes/                    ← plot outline, TODO, #fleeting ideas
├── Archive/                  ← superseded session logs
├── Images/
└── System/                   ← Storyline state; never hand-edit
```

Rename a folder and the matching Storyline view goes blank. Full reasoning:
[[Vault Structure]].

**Acts are books.** Act 1 = Book I, Act 2 = Book II, Acts 3–4 = Books 3–4,
Act 5 = Endgame. `sequence` is continuous across the whole project, not
restarted per act.

---

## 2. Where a new thing goes

| I have… | It goes | Guide |
|---|---|---|
| A dramatised beat — something happening on the page | a scene page | [[Adding a Scene]] |
| Standing truth about a person, place or faction | a codex entry | [[Codex Entries]] |
| Setting rules, theology, magic, tech | `Research/` | [[Codex Entries]] |
| A half-formed thought | `Notes/`, tagged `#sailors-of-the-stars/Flow/Fleeting` | [[Notes, Ideas and the FLAP Loop]] |
| Structural planning across scenes | `Notes/`, tagged `#sailors-of-the-stars/Flow/Outline` | — |
| Something superseded | `Archive/`, tagged `#sailors-of-the-stars/Flow/Archive` | — |

The commonest mistake in this vault's history was putting **scenes inside
character sheets**. That is what caused the sprawl. Beats live on scene pages;
the codex entry keeps a `Moved to scene → [[...]]` pointer.

---

## 3. Canon discipline

- **Never lose a detail the user actually described.** When capturing a scene,
  blocking, or beat, write down everything specific the user said — a terse
  summary that drops a real detail is a smaller canon, not a cleaner one. Full
  reasoning: [[Working With AI Assistants]].
- A locked section is headed `## Name (locked — YYYY-MM-DD)`. Changing locked
  text requires saying so out loud, not a silent edit.
- Unresolved material is headed `## Open` or marked **open** inline.
- **Never invent a name on [[Appendix A]].** That list is the live open-names
  register; [[Name Roster]] holds locked names. Propose → lock → move the row.
- Distinguish *locked canon* from *open question* in every reply. If unsure which
  a thing is, it is open.
- The vault is the source of truth, not a session transcript and not memory.
  Check the file.

Detail: [[Canon Locks and Open Names]].

---

## 4. Link and frontmatter rules

- **Bare wikilinks only.** Write `[[Book I Contact]]`, never the path-prefixed form.
  All 230-odd page basenames are currently unique; keep it that way, because path
  links break on every move.
- **Link every named person, place, thing, faction, god, or titled work** — even when
  the target page does not exist yet. Unresolved links are intentional breadcrumbs;
  plain prose for a proper name is a maintenance miss. Prefer creating a thin stub
  that points at the lock when the referent already lives as a section on another
  page (e.g. `[[Xolvashtor|Xol'vash'tor]]` → [[Lizardmen]]).
- **A name that doesn't match its filename needs a piped link, always** — e.g.
  `[[IIreduss|II'red'uss]]`, never a bare `[[II'red'uss]]`. Frontmatter aliases
  are not reliable enough on their own to trust silently; a bare mismatched link
  went unnoticed for an entire session before it was caught.
- **A citable locked beat gets a real `###`/`####` heading, not a bold lead-in.**
  Obsidian collapses any heading depth, so this costs nothing in outline
  clutter and gains a genuine, checkable anchor — cite it as
  `[[Page#Heading|Page § Heading]]`, never `[[Page]] § Some Label` as plain
  text, which looks like a citation but isn't actually linked to anything and
  can silently point at stale material once the section it names is rewritten.
  Full reasoning: [[Working With AI Assistants]].
- **Inside a table cell, escape the pipe: `[[Page#Heading\|Display]]`.** A
  table's `|` column separator breaks on any unescaped pipe inside a wikilink
  — heading anchor or apostrophe alias, doesn't matter which. Caught once
  already in [[Scene Index]] and [[Appendix A]].
- Image embeds by basename, e.g. an embed of `willow.jpg` with no `Images/` prefix.
- Every page carries a `type:` — `scene`, `character`, `location`, `codex`,
  `research`, `note`, `storyline`. Storyline keys off it.
- Tags are facets, not identity — see [[Tag Scheme]].
- Field reference: [[Storyline Field Reference]]. Starting templates: `templates/`.

---

## 5. Tag namespace (parent vault)

This vault is a **subfolder of a larger Obsidian vault**. Every tag MUST live
under `sailors-of-the-stars/` so the parent vault tag pane can collapse the
project.

- Examples: `sailors-of-the-stars/Book/I`, `#sailors-of-the-stars/Flow/Fleeting`
- **New tags:** always prefix; never invent bare `Book/...`, `Flow/...`, etc.
- **Assistants:** when adding tags, always use the prefix; prefer extending
  existing roots (AI, Arc, Book, Canon, Faction, Flow, Location, Race, Theme,
  Tradition)

---

## 6. Working sessions

Ideation happens in **thoughtmaster**, then lands here as vault edits. The loop
and the rules an assistant must follow: [[Working With AI Assistants]].

Short version: one issue at a time; verify against the actual file before
claiming a fix; never silently reconcile a contradiction — surface it.

---

## 7. Guides

- [[Vault Structure]] — the folder contract and why it is fixed
- [[Adding a Scene]] — scene frontmatter, numbering, act moves
- [[Codex Entries]] — characters, locations, factions, research
- [[Canon Locks and Open Names]] — lock convention, open registers
- [[Notes, Ideas and the FLAP Loop]] — fleeting notes, and how not to grow a second bible
- [[Tag Scheme]] — the six tag roots and what is deliberately not a tag
- [[Storyline Field Reference]] — every frontmatter field Storyline reads
- [[Working With AI Assistants]] — session protocol
- [[Export and Publish]] — Enhancing Export, the Book LaTeX template

## 8. Open maintenance items

- [[Magic Systems Overview]] is an empty stub that [[World Bible]] §5 links to as
  if it holds the tradition table.
- All 50 scenes have empty `pov:` and `location:`.
- Acts 3–4 have no scenes yet.

Related: [[Welcome]] · [[TODO]] · [[Appendix A]] · [[Scene Index]]
