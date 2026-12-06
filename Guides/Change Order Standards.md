---
type: note
title: Change Order Standards
created: 2026-10-05
modified: 2026-10-05
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Change Order Standards

How a change order (CO) is written, revised, checked and applied in this vault. It gathers the rules from [[Working With AI Assistants]], [[Canon Locks and Open Names]] and [[Adding a Scene]] in one place, together with the practice settled through CO-35 to CO-49. Where this page and one of those guides disagree, the guide wins until this page is amended.

## Roles

- **Lincoln** is the director. He decides canon, reviews each CO, and sends it to the agent.
- **The drafting assistant** (Claude) writes the CO. **It never edits the vault.** Its output is the CO file and nothing else.
- **The applying agent** applies the CO exactly as written, in order, and reports. It does not improve, merge, reword or guess. If an anchor is missing it stops and reports.

## The file

- Named `CO-NN.md`, numbered in sequence. A number is never reused.
- COs are applied in number order. Each CO says what it is written **against**.
- One CO may span many pages, but each CO has a theme, and its title names it.

### Header

```markdown
# CO-NN — <theme: the main subjects, separated by semicolons>

**Date:** YYYY-MM-DD · **Rev. N** (rev. 1 HH:MM PT; rev. 2 HH:MM PT: <what changed>; …) · **From:** Lincoln, blocking session with Claude · **Against:** the vault after CO-MM. <any note on anchors>
```

- **Rev history:** one entry per revision, with its time (PT) and a short list of what changed. When the date rolls over, the entry carries the new date. Superseded content is named in the entry ("supersedes …").
- **Against** names the last CO that must already be applied. If an anchor sits in text that an earlier, unapplied CO creates, say so.

### How to apply

The second section, always:

```markdown
## How to apply

Apply Parts 1–6z in order. New files are given in full. Edits are anchored on a heading or on a line's opening words («…»). If an anchor is not found, stop and report it. **Part N is open; do not apply it.**
```

Keep the Part range in that sentence in step with the Parts that actually exist.

A **Names** line follows when the CO names anyone. It lists what is newly locked, and what stays unnamed and must not be invented.

## Parts

- One Part per target file, or per tightly related group of files: `` ## Part 6g — `Codex/Locations/Oriens.md` ``.
- Parts are numbered 1, 2, 3 … and sub-lettered when added in revision: 6a … 6z, then 6aa, 6ab. Parts are never renumbered after review starts.
- Inside a Part, the edits are numbered **1.**, **2.**, ….
- Separate Parts with `---`, but **never between two edits of the same Part**.
- **The last Part is always the Open part:** `## Part N — Open (do not apply; for Lincoln)`.

### Edit forms

Use only these forms. Each one names its anchor exactly.

| Form | Wording |
|---|---|
| New file | `` ### New file: `Path/Name.md` `` followed by the **whole file** in a fence |
| Insert before a heading | `Insert immediately **before** the heading «## Heading text»:` |
| Insert after a line | `After the line beginning «- **Opening words**», **add**:` |
| Insert inside a section | `` In `## Section`, after the line beginning «…», **add**: `` |
| Replace text | `` In the line beginning «…», replace `old text` with: `` followed by the new text in a fence |
| Run a tool | One line: the exact command (for example `Tools/scenetool insert … --apply`, then `check`) |

- **Anchors are verbatim.** Copy them from the file, including em dashes, curly quotes (`“Art”`), lock suffixes and dates. An anchor must match exactly once.
- **Prefer heading anchors.** They survive other edits; line anchors can be changed by an earlier CO.
- When two COs insert before the same heading, say which order the sections should end up in.
- **Content goes in four-backtick fences** (an opening line of four backticks followed by `markdown`) so that triple-backtick code inside the content survives.

## Canon inside the content

### Locks

- Headings carry `(locked — YYYY-MM-DD)`. The first line under the heading is `*Locked — YYYY-MM-DD (Lincoln; CO-NN).*`
- **Lincoln's words are kept close to verbatim and set in bold.** Never compress them, never smooth them, and **never lose a detail he described**.
- A citable beat gets a real heading (`###`/`####`), not a bold lead-in.
- Later dates amend a lock and never replace it: `(locked — A; amendment B)`.
- If Lincoln offers something tentatively ("I was thinking…"), record it as **his idea, not locked**.
- If something is undecided, write *not yet decided (date)*. Never fill the gap.

### Derived material

- The assistant's own inferences are marked `*(Derived — CO-NN; for review.)*`. They are never written as locks.
- Derived notes go in a `Derived` subsection or a `Story levers (derived …)` section, or as a marked bullet next to the lock they comment on.
- When Lincoln confirms a derived note, it becomes a lock in his words. When he rejects one, it is struck through.

### Supersession — amend, don't replace

- Locked text is never deleted or silently rewritten. Strike it and say why:
  `~~old text~~ *Superseded — YYYY-MM-DD (rev. N): <reason> (§ link).*`
- This also applies **inside an unsent CO** once Lincoln has seen a locked line. The history stays readable.
- A plain typo in an unsent CO (for example "Book V" for "Book IV") may be corrected in place. Record the correction in the rev history.
- When the change alters vault canon (rather than text new in this CO), the edit strikes the old line on its page with the date. The rest of that line or paragraph is left as it is.

### Contradictions

- **Never reconcile a contradiction silently.** Lock what is unambiguous. Hold the contested part in the Open part, quoting both sides and giving the options.
- If new material conflicts with a vault lock, quote the vault line in the Open item.
- If a statement can be read two ways, lock it word for word and ask which reading is meant.

### Names

- **Never invent a name.** Unnamed roles go on [[Appendix A]] (`— **OPEN**`), with a citation to the page.
- When Lincoln locks a name: add the row to [[Name Roster]], remove the Appendix A row, and update the CO's Names line and every "unnamed" or "OPEN" mention in the CO.
- Names that are deliberately left unnamed stay unnamed. They are not open items.
- When canon deliberately avoids a real-world name (for example, the real deity behind [[Xolvashtor|Xol'vash'tor]]), the inspiration goes in an *Author's note* without that name.
- The assistant may propose names when asked, with reasons. Only Lincoln's choice is locked.

### Links and syntax

- Bare wikilinks only, with no path prefixes.
- **Wikilink every named person, place, thing, faction, god or titled work**, even if the page does not exist yet.
- A name that does not match its filename always takes a piped link: `[[IIreduss|II'red'uss]]`, `[[Narcissah|Nar'ciss'ah]]`, `[[Brunnhild|Brünnhild]]`.
- Cite headings with real anchors: `[[Page#Heading text (locked — date)|Page § Label]]`. Check that the heading text exists exactly as written.
- **In a table cell, escape the pipe:** `[[Page#Heading\|Label]]`.
- Tags are always nested: `sailors-of-the-stars/…`.
- **Never edit `System/`. Never rename Storyline folders.**

## Scenes

- A new scene is **two files in `SceneNotes/`**: `<Title> - Notes.md` and `<Title> - scene.md`. Nothing goes in `Scenes/` ([[Adding a Scene]], CO-38).
- The notes file opens with a callout giving the **intended position**. It then has Beats (locked), Context, Derived, and Open sections.
- The scene stub has **every custom field filled**: `type`, `title`, `status: idea`, `pov`, `characters`, `location`, `synopsis`, `notesFile`, `sourceNote`, `created`, `modified`, `tags`.
  - If the POV character or location has no page, **create a sheet or stub** rather than leave the field empty. A deliberately unnamed figure gets a descriptive sheet, never an invented name.
  - When the POV or location is genuinely undecided, say so in the stub's callout and list it in the notes file's Open section and the CO's Open part.
- Titles are working titles; say so.
- **Placement is one line**: the `Tools/scenetool insert` command, run only once Lincoln gives the position. Run it without `--apply` first, then with it, then `check`. If chapter numbers move, use `--report-prose` ([[Working With AI Assistants]], CO-40).
- A prologue is placed so that existing chapter numbers do not change. If the tool cannot do that, create the SceneNotes files only and report.

## The Open part

- Items are numbered and **never renumbered**. New items are appended.
- An answered item is struck and annotated, never deleted:
  `12. ~~**His name.**~~ *Locked — 2026-10-01: Publius Gloriosus Pulcher.*`
- A partly answered item keeps its unanswered remainder: `… *Partly answered — date: …* Still open: …`.
- Items waiting on wider structure are marked as such (for example "waits on blocking Books II–III"). They do not block applying the CO.
- Questions are written so that someone who has forgotten the context can answer them. Give the background, quote the conflicting lines, and offer the options.
- Each character or page Part may keep its own `## Open` list, mirrored in the CO's Open part.

## Revising a CO

- **An unsent CO is revised in place.** Bump the rev number, add the rev-history entry, and keep a backup of every revision (`CO-NN.revN.md`).
- **Once sent, a CO is frozen.** Later changes go in a new CO, which strikes or amends what the earlier one wrote.
- Each round of Lincoln's answers is one revision. The reply to him lists what was locked, what was struck, any derived notes, and the new or remaining open items.

## Checks before sending

1. **Anchors:** every «…» anchor and every heading anchor matches exactly once in the target. Check against the working copy plus the text that earlier COs add. The working copy may predate pages that unapplied COs create.
2. **Fences:** the count of four-backtick fence lines is even, and every Part's content is closed.
3. **Part list:** the How-to-apply range matches the Parts present. The Open part is last.
4. **Separators:** there is no `---` between edits of the same Part.
5. **Names:** no invented names. Appendix A and Name Roster rows agree with the Names line.
6. **Links:** piped links for punctuation names, escaped pipes in tables, nested tags, and no `System/` edits.
7. **Locks:** every new lock carries a date and "Lincoln". Every inference is marked derived. Superseded text is struck, not deleted.
8. **Contradictions:** each one is surfaced in the Open part with both sides quoted.

## Applying a CO (for the agent)

1. Apply the Parts in order, exactly as written.
2. If an anchor is missing or matches more than once, **stop and report**. Do not guess.
3. Do not apply the Open part.
4. Run any tool commands exactly as given, with the plan-then-apply-then-check routine.
5. Report: the Parts applied, any anchor failures, and the tool output.

## Keeping the front page and indexes current (added — 2026-12-05; pending Lincoln's review)

The root `README.md` is the human front page on GitHub, and each folder has a `README.md` index written in **relative markdown links** (GitHub does not render wikilinks). Storyline ignores these files because they carry no `type:` frontmatter.

- **After any `Tools/scenetool --apply`**, run `python3 Tools/build_scene_index.py .` from the vault root. It regenerates `Scenes/README.md` and `SceneNotes/README.md`. Never hand-edit those two files.
- **A new codex, research or notes page** gets one line in its folder's `README.md`: `- [Title](File%20Name.md): when to read it.` A deleted or archived page loses its line.
- **A CO that changes the premise, the world summary, a book's one-line plot or the main cast** includes a Part that updates the matching passage of the root `README.md`, and moves its "Summary current as of" line to that CO.
- Inside the indexes, link with relative markdown links, URL-encoded (spaces as `%20`), never wikilinks.

Related: [[Working With AI Assistants]] · [[Canon Locks and Open Names]] · [[Adding a Scene]] · [[Appendix A]] · [[Name Roster]]
