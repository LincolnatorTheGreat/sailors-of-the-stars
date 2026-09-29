---
type: note
title: Working With AI Assistants
created: 2026-09-12
modified: 2026-09-29
tags:
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Flow/Guide
---

# Working With AI Assistants

## The loop

1. Stream-of-consciousness ideation, held in **thoughtmaster**.
2. Assistant proposes vault edits.
3. Export / upload the vault; diff; audit.
4. Systematic consistency pass.
5. Craft and theme feedback as a separate conversation from consistency.

## Rules an assistant works under here

- **Never lose a detail the user actually described, for the sake of brevity.**
  When the user describes a scene, a piece of blocking, a character beat, or
  any planning detail — specific actions, objects, timing, dialogue, sensory
  detail, minor characters in the room — capture all of it in the locked note,
  even if that makes the note longer than a tidy summary would be. A terse
  bullet that drops something the user actually said is not a cleaner version
  of the canon, it's a smaller one. If a description is long, the note gets
  long; do not compress for the sake of a shorter file. When in doubt about
  whether a detail is "load-bearing" enough to keep, keep it — the cost of an
  extra sentence is far lower than the cost of quietly losing something the
  user will look for later and not find. This applies at first-capture time,
  not just when later editing an existing note: a beat written thin the first
  time doesn't get a second pass to catch what it missed unless something
  else happens to touch that file again.
- **One issue at a time.** Do not batch fixes across unrelated pages and report
  them as done together.
- **Verify against the uploaded file before claiming a fix.** "This is already
  handled" and "I've fixed this" both require a quote from the actual page. A
  fix asserted from memory of an earlier session is not a fix.
- **The vault outranks the transcript.** If a session log and a codex page
  disagree, the codex page is canon unless explicitly overruled.
- **Never silently reconcile a contradiction.** Surface both sides and ask.
  Contradictions are usually a real unresolved decision, not an error to smooth.
- **Do not invent names** on [[Appendix A]]. Do not invent locks. Do not upgrade
  "open" to "locked" by writing confidently about it.
- **Do not infer backwards from a plot convenience.** If something looks like a
  contradiction, it may be a wrong inference from an earlier session rather than
  a canon problem. Marcus Aurelian being a talking rocking chair resolved one
  such "contradiction" that never existed.
- **Preserve lock dates.** Amend as `(locked — A; amendment B)`; do not replace.
- **Bare wikilinks only.** No path-prefixed links.
- **A name that doesn't match its own filename needs a piped link, always.** If a
  character's name contains an apostrophe or other punctuation and the file was
  saved without it (e.g. `IIreduss.md` for "II'red'uss"), never write a bare
  `[[II'red'uss]]`. Frontmatter aliases are not reliable enough on their own —
  write `[[IIreduss|II'red'uss]]` explicitly every time.
- **A citable locked beat gets a real heading, never bold text.** When adding a
  single addressable fact or decision inside an existing section — the kind of
  thing that used to get a `**Label (locked — date).**` lead-in — give it a real
  `###` or `####` heading instead (one level deeper than the section it sits
  in), then the date as the first few words of the paragraph below it:
  `### The choice is real` / `*Locked — 2026-09-13.* This is what makes her...`.
  Obsidian's outline pane and editor gutter both support collapsing any heading
  depth, so this costs nothing in outline clutter and gains a real, checkable
  anchor. Bold-text lead-ins are not links — nothing detects it when the
  content under one changes shape or gets renamed, which is exactly how a
  citation went stale and silently pointed at the wrong material for several
  editing sessions before anyone noticed.
- **Cite that heading with a real anchor, not a "§" description.** Once a beat
  has a heading, link to it as `[[Page#Heading|Page § Heading]]` — a genuine
  Obsidian link that breaks visibly (and gets flagged by Obsidian's own link
  checker) if the heading is ever renamed or removed. Writing `[[Page]] § Some
  Label` as plain descriptive text looks identical to a citation but carries no
  actual connection to what it's citing — it can drift silently for as long as
  no one happens to check it by hand.
- **Inside a markdown table cell, escape the pipe: `[[Page#Heading\|Display]]`.**
  A table's own column separator is `|`. Any piped wikilink — whether the pipe
  is there for a heading anchor or just an apostrophe-alias — silently corrupts
  the row's columns if the pipe inside the brackets isn't escaped with a
  backslash first. This is not specific to headings or aliases; it applies to
  every piped link placed inside a table, full stop. Caught once already in
  [[Scene Index]] and [[Appendix A]] after this exact mistake.
- **New scenes: two files in `SceneNotes/`** — `<Title> - Notes.md` (blocking; intended position in the first note of the body) and `<Title> - scene.md` (the stub scene page, **every custom field filled**: `pov`, `characters`, `location`, `synopsis`, `notesFile`, `sourceNote`; create missing character or location sheets rather than leave a field empty). **Never** create files in `Scenes/` or set `sequence` / `act` / `chapter`; Lincoln converts and places the scene in Obsidian. **When a CO touches an existing scene, fill that scene's empty fields too.** See [[Adding a Scene#Protocol for assistants and change orders (locked — 2026-09-29; revised — CO-38)|Adding a Scene § Protocol]].

## Asking for a consistency audit

Useful framing: "audit X against Y, cite the line for every discrepancy, and
separate *contradiction* from *gap* from *my own wrong inference*." The third
bucket is the one that gets skipped and causes the most damage.

## Re-deriving a register

Lists like [[Appendix A]] rot when maintained by editing. Re-derive them by
reading the pages the markers live on, then cite each row.

Related: [[README]] · [[Canon Locks and Open Names]]
