---
type: research
title: Fluidic Computers
researchType: technology
aliases:
  - FLODAC
  - Fluidic computer
created: 2026-09-29
modified: 2026-09-30
tags:
  - sailors-of-the-stars/Book/I
  - sailors-of-the-stars/Book/II
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Canon/Open
---

# Fluidic Computers

## The rung between relays and nuvistors (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- An **intermediary technology between the relay computers** ([[01-47 The Relay Computer]]) **and the nuvistor computers** ([[Jīnshū#Sealed nuvistors for Terra (locked — 2026-09-28)|Jīnshū § Sealed nuvistors for Terra]]): **FLODAC-type fluidic computers with electropneumatic I/O**.
- **The CPU and memory can be injection-moulded**, with **the moulds made by modern CNC machining**, **for the basic logic gates**.
- **The name:** the **FLODAC** was a **historical experimental fluidic binary computer** (§ The historical FLODAC).

## Order, and why fluidics win production (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- **The relay computer comes first, to show [[Lucius Aurelian|Lucius]] the principle of the computer** ([[01-47 The Relay Computer]]).
- **The FLODACs go into production early in [[Book II]]** (Lincoln, 2026-09-29, correcting his "early in Book I"). The reasons:
  - **They are easier to mass-manufacture than relay computers.**
  - **They can operate at slightly higher clock speeds than electromechanical relays.**
  - **When well designed, they can be more reliable than relays**, which can become unreliable through **mechanical failure**, **oxidation on the contacts**, and **welding of the contacts**.
- **The first-generation computers run at less than 1 kHz clock speed.**
- **After the nuvistors arrive (locked — 2026-09-29):** the nuvistors are **more expensive and less available** than the **comparatively cheaply mass-manufacturable FLODACs**. So the FLODACs **serve as terminals, and even as the normal business computer, for some time before being replaced**, and they **remain as terminals for even longer**, because they are cheap and readily made.

## Terminals — the printer is easy, the keyboard is hard (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*

### Output — a Selectric-type type ball

- **Making output devices for the teletypes is much simpler than making keyboards.** (Lincoln's source: engineerguy's video on the mechanism of the IBM Selectric typewriter.)
- It **only needs a precisely made whiffletree pulling on two cables to articulate the ball**.
- The linkages can be **injection-moulded plastic**, which **only need accuracy in one set of CNC'd modern injection moulds**.
- **The type ball itself can be injection-moulded, in chromed plastic.**
- **Chroming is done on the ground (locked — 2026-09-29).** The type ball's plastic is **a conductive polymer with graphite filler**, so the moulded balls **are used as plating electrodes in a plating bath**. **The chromium comes from the [[SEMTECH]] ore-extraction line, using local, untapped chromium ore.** **Not much is needed per printer.**
- **An ink ribbon will suffice for inking.**
- That **largely solves the problem of a mass-producible text *output***.

### Input — a 3×4 digraph keyboard

- **Keyboards are harder.**
- **A keyboard that uses digraphs on a 3×3 key grid, with 3 additional buttons (making a 3×4 grid) for shifting and special functions**, makes the entry device **massively simpler**, **at the cost of slightly less usability and typing speed**.
- **It can be learned and used effectively in daily typing.** Lincoln types every day on a variant of the **MessagEase** keyboard on his phone, so he knows this from personal experience.
- **Slower text input is probably better for the first-generation computers anyway**: they run at **less than 1 kHz**.
- **The 12-key keyboard becomes ubiquitous (locked — 2026-09-29)**, which **makes future mobile and personal devices built on the vacuum microelectronics much easier to deploy**: **no touchscreens, just 12 buttons below the screen** ([[Jīnshū#Cold-cathode vacuum microelectronics (locked — 2026-09-28)|Jīnshū § Cold-cathode vacuum microelectronics]]; Books III–V).
- **Shifting works as effectively trigraphs, so every character code is unique (locked — 2026-09-29).**
- **This "two or three out of 12" code is nearly ideal as a column encoding for punch cards too, so the keyboard and the punch-card reader can share decoder circuitry.**
- *(derived — CO-43)* The historical Hollerith card also has **12 punch rows per column**. Two-of-12 gives 66 codes and three-of-12 gives 220, so 286 in all.

### The character set (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- They use **an extended ASCII code for the actual binary representation**: **Latin characters**, with **a logographic hexadecimal numeral character set in the extended part, past 127**.
- **Base-256 symbols:** the Cumings–Vītoliņš base-256 symbols are **an existing Unicode extension in the colonists' future**, so they **just use the codes for that**.
- **When the computers are complex enough to need a character set larger than extended ASCII, they just use Unicode.**
- **Sasha's gift to the [[Kitsune Empire]]:** the full Unicode character set, as the solution to their own writing system's encoding troubles ([[Kitsune Empire#Sasha's Unicode gift (locked — 2026-09-29)|Kitsune Empire § Sasha's Unicode gift]]).

### Sasha's numerals (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- **[[Sasha Veld|Sasha]], being Sasha, takes the opportunity to replace Arabic numerals with the binary logographic versions, even in base-10 use.**
- **Extending to base 16 is then just a matter of extending the numerals to their full intended set.**
- **They are in print from Book I:** the ch. 33 tables use the hexadecimal logographic numerals, and **large-precision tables are hexadecimal by default**. Full lock: [[The Press and the Tables - Notes#Hexadecimal tables — "do it right the first time" (locked — 2026-09-29)|The Press and the Tables § Hexadecimal tables]].
- **The glyphs (locked — 2026-09-29):** the numerals are **the symbols proposed by MacKenzie Cumings and Valdis Vītoliņš, "New Symbols for Base-16 and Base-256 Numerals"**, *International Journal of Computer Science & Engineering Technology* (IJCSET), Vol. 8, No. 6, June 2017, pp. 205–212, ISSN 2229-3345 (also arXiv:1707.03751).
  - *(reference — from the paper; check the exact stroke-to-bit layout against its figures before drawing them)*
    - The digit shapes are **based on binary numerals**: a **"stick matrix"**, where the positions of the lines encode the bits and "the number a symbol encodes is the sum of these powers of two".
    - **Zero and one keep familiar shapes.** Zero and eight get extra lines so they can't be confused with one.
    - Each digit takes **no more than two pen strokes**, and the set is **seven-segment-display compatible**.
    - **Pairs of hex digits combine by ligature into single base-256 symbols.**
    - The authors released **open-source fonts** for the symbols.
- Context: Lucius's baseline is **Roman numerals and the abacus**; the printed tables are what spreads positional notation ([[Book I — Structure Draft]], the "Positional numerals" bullet; [[01-74 The Terror Ladder]]).

## The first fluidic computer — on the page (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- **The first fluidic machine gets a page** (a scene; early [[Book II]]) — [[The Smoke Gate - Notes]].
- **[[Lucius Aurelian|Lucius]] doesn't fully understand the mechanism of the fluidic valves**, **while fully understanding the economic implications of an injection-moulded computer**.
- **It is only after a demonstration with a smoke generator and a transparent fluidic logic gate that Lucius understands how they work.**
- **Lucius's POV; [[Sasha Veld|Sasha]] demonstrates, and also shows CFD simulations of the gates** (locked — 2026-09-30).

## Where relays stay (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- **Multiple relay computers are made as teaching tools.**
- **Some computers are made with relays in the CPU, for the adders.** With relays you can use **the Zuse dual-carry-rail adder design**, which **gets the sum in one clock**; that **is more difficult to do with FLODACs**.
- **Relays can have absurd fanout**, which is **why the Zuse adder can work for wide adders without carry-propagation delay**.

## Memory (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*

### RAM — fluidic

**The RAM is fluidic.**

### "Disk" — pneumato-electromechanical, and slower

**The disk is pneumato-electromechanical, and slower** than the RAM.

- **Writing — pneumatic selection.** **Pneumatic multiplexers choose the X, Y and Z lines to energise pneumatically.**
- **The memory element is a physical bistable switch that is actuated pneumatically:**
  - **a copper cylindrical slug** (or **a copper-coated conductive plastic slug, for lower mass**),
  - **in a bent tube with the bend pointing up**, **so the slug is held stably at either end by gravity**.
  - **In one of its positions, it shorts two wires.**
- **Reading — electrical sensing through a second, electropneumatic multiplexer.**
  - The **multiplexer's one-to-many pyramid is fluidic**, **with pressure switches at the output layer**.
  - It **energises electrical X, Y lines on a given Z plane**, which **will either conduct or not conduct to a sense output, based on the position of the bistable switches**.
- *(derived — CO-43)* The stored bit is **mechanical**, so the store keeps its contents with the power and air off, and reading it does not disturb it.

## The plastic (locked — 2026-09-29)

*Locked — 2026-09-29 (Lincoln).*
- **The plastic is made locally, with catalysts sent down from orbit.**
- **There is enough thermal and electrical power to make syngas into larger hydrocarbons by Fischer–Tropsch, and by tar distillation.**
- That **allows phenolic resins and other polymers, such as polystyrene and engineering plastics**.
- **The colonists have modern chemical-engineering knowledge, and can make small quantities of advanced catalysts when needed.**
- *(derived — CO-43)* Syngas is already on the ground in Book I: the water-gas plant in the turbines chapter ([[01-62 Turbines]]).

## The historical FLODAC (reference — checked 2026-09-29)

From the original paper (Gluskin, Jacoby and Reader, UNIVAC Division of Sperry Rand, 1964):
- **A pure-fluid digital computer.** Its logic is built from **NOR elements**: about **250** in the working circuit, **280** installed with spares.
- **The NOR elements were made by injection-moulding a thermoplastic into a machined metal master.** That is the historical precedent for the lock above.
- **Nominal clock: 10 cycles per second.** Simpler test circuits reached 250.
- **Four-bit words** (two-bit opcode, two-bit address), **four words of flip-flop memory**, and four instructions: add, transfer, conditional jump, halt.
- **Supply pressure: 20 inches of water** (about 0.8 psi), which is low-pressure air.
- **I/O was manual:** bleed holes pressed with a finger, and coloured balls in glass tubes as indicators. The vault's **electropneumatic I/O** replaces this.

## How it fits (derived — CO-43; for review)

- *(derived)* **Electropneumatic I/O** means solenoid valves in, pressure switches out. That lets a fluidic core talk to the **teletype and telegraph** terminal network ([[Colonial Side#Terminals, tablet mainframes and agents (locked — 2026-09-28)|Colonial Side § Terminals]]).
- *(derived)* The moulds come from colonial CNC machines ([[Why Land - Notes#The CNC demonstration and packing (locked — 2026-09-26; CO-33 rev. 3; placement resolved — CO-34 flag 20)|the CNC Sasha packs]]); the moulding and the air supply are local work.
- *(derived)* Fluidic logic needs **no sealed glass, no vacuum, and no semiconductor purity**. That fits the Air Arm principle of avoiding "silicon-level material purity" ([[Air Arm#Part 8 — Lasers, detectors, cartridges (locked — 2026-09-26; CO-30)|Air Arm § Part 8]]).
- **On [[Aphrodite]] (locked — 2026-09-29; CO-44):** Sasha helps the balloon-city crew build **surface rovers with high-temperature vacuum circuitry and electrofluidic control systems** (mid to late Book II) — see [[Aphrodite#Surface rovers (locked — 2026-09-29)|Aphrodite § Surface rovers]].

## Sources

- R. E. Gluskin, M. Jacoby, T. D. Reader, "FLODAC — A Pure Fluid Digital Computer", AFIPS Fall Joint Computer Conference, 1964 — https://dl.acm.org/doi/10.1145/1464052.1464112

## Related

[[Colonial Side]] · [[Mimir]] · [[Jīnshū]] · [[01-47 The Relay Computer]] · [[Book I]] · [[Book II]]
