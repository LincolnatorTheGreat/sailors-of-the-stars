---
type: note
title: Tag Scheme
created: 2026-09-12
modified: 2026-09-13
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Tag Scheme

Reorganized 2026-09-12, restructured 2026-09-13. **10 roots, 70 distinct tags,
526 applications across 232 non-scene pages. Scenes carry zero facet tags.**

## The rule

**Filenames are identity. Links are relationship. `type:` is what the page is.
Tags are facets — the cross-cutting things none of the above can express.**

Convention: `Capitalised_Underscore`, no apostrophes, no spaces.

## Scenes carry no facet tags — this is load-bearing, not a preference

Storyline's Plotline board reads `tags:` on every scene as a candidate narrative
thread (`sceneStore.sceneValues()...tags`, confirmed in `main.js`). Any facet tag
on a scene — `Book/I`, `Canon/Locked`, anything — shows up there as a fake
plotline next to real ones like "Willow's redemption." So scenes get their
faceting for free through purpose-built fields instead: `act` gives book,
`status` gives draft state, `characters`/`pov`/`location` give the rest. Reserve
scene `tags:` for genuine narrative plotlines you name later. **Never add a
facet tag to a file under `Scenes/`.**

## The nine facet roots (plus Canon)

| Root | Question it answers | Values in use |
|---|---|---|
| `Canon/` | Is this settled? | `Locked`, `Open` (`Contested` reserved, unused) |
| `Flow/` | Where in the workflow? | `Fleeting`, `Outline`, `Index`, `Guide`, `Archive`, `Meta` |
| `Book/` | Which book? (non-scene pages only) | `I`, `II`, `III`, `IV`, `V`, `VI`, `VII`, `Endgame` — ~~**`III`/`IV` still empty**, see below~~ *superseded — CO-28 (2026-09-24):* seven books, Act N = Book N; `V`/`VI`/`VII` added. `Endgame` stays on codex/research pages for now (CO-28 Part 6 item 5) |
| `Race/` | Which people? | `Human`, `Kitsune`, `Oni`, `Lizardman`, `Wood_Elf`, `Snow_Elf`, `Cat_Person`, `Tanuki` |
| `Tradition/` | Which magic? | see hierarchy below |
| `Faction/` | Which polity/house? | `House_Aurelian`, `Kitsune_Empire`, `Lizardman_Empire/Lich_Generals` |
| `AI/` | Which machine? | `Agent`, `Main_Ship`, `Main_Colony_Ship`, `Base`, `Industrial`, `Mining`, `Swarm_Admiral`, `Spaceplane`, `VTOL`, `Truck`, `Runabout` |
| `Location/` | Which place? | the 19 `Codex/Locations` pages (13 prior + six successors under CO-18), tag = page name with spaces/em-dashes folded to underscores |
| `Theme/` | Which recurring idea? | see list below |
| `Arc/` | Which named throughline? | see list below |

## Tradition/ — mirrors Magic Systems.md §0–8, not a flat list

`Magic Systems.md` already had its own numbered taxonomy; the tag tree now
matches it instead of duplicating it badly. Four systems are 1:1 with a single
page and stay flat. Two are genuinely 1:many and get a third level, because the
vault's own text says so — `Witches.md` states witches/hags/succubi/nymphs
"share the same fuel," and §3 groups four Kitsune practices together:

```
Tradition/Platonic_Mages        (§1 Human)
Tradition/Spirit_Bonding        (§2 Elven)
Tradition/Holy_Light_Magic      (§4 Christian)
Tradition/Necromancers          (§5 Lizardman)
Tradition/Kitsune_Magic/Onmyouji
Tradition/Kitsune_Magic/Shrine_Maidens
Tradition/Kitsune_Magic/Ninja
Tradition/Kitsune_Magic/Oni_Ki
Tradition/Witchcraft/Witches
Tradition/Witchcraft/Hags
Tradition/Witchcraft/Succubi
Tradition/Witchcraft/Nymphs
```

Each Tradition page also carries the `Race/` it belongs to (Kitsune practices →
`Race/Kitsune` except Ninja → `Race/Cat_Person`+`Race/Tanuki`, the two subject
races who actually staff the ninja orders; Oni_Ki → `Race/Oni`; Witchcraft
family → `Race/Human`, since Kyouka and Tullia are both human-derived).

Every character who practices one of these got migrated off the old flat tag
(`Tradition/Ninja` → `Tradition/Kitsune_Magic/Ninja`, etc.) — this touched
Kyouka, Tullia, Willow, Shizune, Inari Nao, Inari Haruka, Inari Tamamo, Kamo no
Norimasa, Tetsuyama Kurenai, The Satyr, Faustina Aurelian.

## Race/ — dropped Dwarf, added the two you caught

Mimir is dwarf-*presentation* for a mining AI, not a biological race — he
carries `AI/Agent`, not `Race/`. `Cat_Person` and `Tanuki` are real Kitsune
Empire subject races (household servants, the ninja orders) that existed in the
prose but were never tagged. Fixed one real bug while adding them: Shizune's
frontmatter said `Race/Kitsune` while her own body text says "Cat-person. They
age like people. Kitsune do not." — corrected to match her actual page.

AI characters carry no `Race/` tag at all; `AI/` is the equivalent facet for
them. Verified against self-declared race in body text for every character
page — only Shizune and two untagged local humans (Court Spymaster, Yume-tan's
Captain) needed fixing.

## Location/ — the 19 Codex/Locations pages

Two stubs added earlier to match places `Geography.md` names: `Beastman_Steppe`,
`Coastal_Regions`. **CO-18 (2026-09-22)** added six successor-state location
pages: `Aurelia`, `Occidens`, `Severiana`, `Scaevolana`, `Mediterranea`,
`Oriens`. `The_Imperial_Capital` redirects to [[Aurelia]] § Capital. Tag applied
wherever a page substantively names the place — this is a keyword match, so it's
recall-heavy; if a tag shows up on a page that only mentions a place in passing,
that's a loose end to trim, not a structural problem.

## Theme/ — grounded in recurring text, one root added this pass

`Worth`, `Basilisk`, `Sanctuary`, `Succession`, `Abandonment_Motherhood`,
`Contact`, `Uplift`, `Validation`, `Pacifism`, and **`Pride`** — added once the
away-team pride material made it clearly recurring (Marcus, Sasha, Jack, Helen,
Constantine all carry a version of it as of 2026-09-13). `Succession` is the
broadest — many hits are geopolitical ("successor state"), not the succession
question as a theme. Worth a look if it feels too promiscuous.

Theme and Arc tags are pattern-matched against the actual prose, not
hand-curated one page at a time — that made a full pass tractable, but it means
precision is lower than Race/Tradition (which are closer to facts). Treat
over-inclusion here as a trim task, not a sign the method is broken.

## Arc/ — named throughlines already in the outline text

`Constantine`, `Kyouka_Helen_Faustina`, `Brandt_Tamamo_Romance`, `Felix`,
`Lucius_Realization`, `Kitsune_First_Contact`, `Lizardman_Invasion`,
`Salting_Clock`, `Kyoukas_Hunt`, `Willow`, `Ruth_Rescue`, `Society_Reveal` — all
lifted from headings or phrases already in `Notes/`, not invented.

## Plot/ — the only root allowed on scenes (CO-39 — 2026-09-29)

Scene `tags:` now carry **narrative plot threads**, and only those: `sailors-of-the-stars/Plot/<Thread>`. That is the use this page reserved above. The thread list and each thread's definition live on [[Plot Threads]]; add a thread there before tagging it. A scene carries a thread's tag only if it **moves** the thread. `Plot/` is **never** used on non-scene pages (they use `Arc/`); facet roots are **never** used on scenes. Where a thread matches an `Arc/` name, it uses the same name.

## Known gaps after this pass

- ~~**`Book/III` and `Book/IV` are still empty.** The outline page is titled
  `Books 3-4`; nothing contains the literal string `Book III` or `Book IV`.
  Tag by hand once that material exists.~~ *superseded — CO-28 (2026-09-24):*
  the series is seven books. [[Book III]], [[Book IV]], [[Book V]], [[Book VI]]
  and [[Book VII]] now exist and carry `sailors-of-the-stars/Book/III` …
  `sailors-of-the-stars/Book/VII`; [[Books 3-4]] and [[Endgame]] are redirect
  stubs. Scene files still carry no facet tags (their book is `act:`), so the
  CO-28 "replace `Book/Endgame` on moved scene files" step found nothing to
  replace. Retagging `Book/Endgame` across codex/research pages is deferred
  (CO-28 Part 6 item 5).
- **`Canon/Contested`** is declared, unused. Apply if a real contradiction ever
  needs marking as unresolved rather than just open.
- **Theme/Arc precision** — see above. Spot-check before trusting a narrow
  query on either root.

## TagFolder settings (applied 2026-09-13)

```json
{
  "reduceNestedParent": true,
  "mergeRedundantCombination": true,
  "hideItems": "NONE",
  "displayFolderAsTag": false
}
```

- `reduceNestedParent` — merges same-root siblings visually (`Race/Kitsune` and
  `Race/Oni` collapse into one `Race` folder).
- `mergeRedundantCombination` — drilling `Canon/Locked → Race/Kitsune` and
  `Race/Kitsune → Canon/Locked` land on the same folder instead of creating two
  paths for the same notes. Matters with ten facet roots to approach from.
- `hideItems: NONE` — a note shows up at every tag level it matches, not just
  the deepest combination. Most pages carry 2–5 tags total; hiding intermediate
  levels would bury single-facet pages.
- `displayFolderAsTag: false` — keeps Storyline's plumbing folders (`Codex`,
  `Scenes`, `Act 5`) out of the tag tree.

## Renaming later

Tag Wrangler is installed. Right-click a tag in the tag pane → Rename, and it
propagates across every page. Never find-and-replace tags by hand.

Related: [[Vault Contract]] · [[Notes, Ideas and the FLAP Loop]] · [[Canon Locks and Open Names]]
