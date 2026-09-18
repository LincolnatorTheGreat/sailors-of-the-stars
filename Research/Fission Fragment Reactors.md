---
type: research
title: Fission Fragment Reactors
researchType: worldbuilding
created: 2026-09-17
modified: 2026-09-17
tags:
  - sailors-of-the-stars/Canon/Locked
---

# Fission Fragment Reactors

Secondary/auxiliary in-system propulsion for [[Astrassil]] ("Dori"/[[Aelindoriel]]) and [[Yume-tan]], distinct from their primary drives (Astrassil's Orion pulse drive per [[Core Premise]]; Yume-tan's centrifugal carbon-nanotube tether rocket per her own sheet). Used for **highly efficient, lower-thrust maneuvers** in deep space.

## The general concept (locked — 2026-09-17)

Instead of using reactor heat to warm a separate propellant, the **fission fragments themselves** — daughter nuclei flung apart at a meaningful fraction of light speed by the energy of fission — are the exhaust. No separate reaction mass is added, so theoretical Isp is enormous (real proposals: plausibly hundreds of thousands of seconds), at the cost of very low thrust, limited by how many fragments the reactor can actually produce and eject per second.

**The core engineering problem this design has to solve:** fission fragments have an extremely short range inside solid matter — a fragment born inside bulk fuel would normally just slam into surrounding material and thermalise before escaping. The real-world proposed fix is spreading the fissile material impossibly thin (dust, fibre mat, thin coating on fine particles) so a fragment born anywhere has a real chance of reaching a surface and escaping. **A dusty plasma of fissile material is that solution taken to its natural extreme**, and is the shared architecture behind both reactors below.

## Astrassil / Aelindoriel ("Dori") — the breeder (locked — 2026-09-17)

- **Moderator/coolant:** **heavy (deuterated) water**, doing three jobs at once:
  1. Cooling the **solenoid coils** that magnetically suspend/confine the dusty plasma core.
  2. Acting as the **neutron moderator** (heavy water is a genuine, low-neutron-absorption moderator — the real basis of thorium-cycle heavy-water reactor research).
  3. Carrying **dissolved thorium nitrate**, bred by surplus neutrons into **U-233**, closing the fuel cycle.
- **Why a breeder:** self-sufficiency on thorium — more abundant system-wide than enriched fissile material — suits a flagship on a one-way, no-resupply mission that needs to last indefinitely.

## Yume-tan — the burner (locked — 2026-09-17)

- **Not a breeder** — a simpler, more aggressively performance-optimised design, no breeding blanket to maintain.
- **Coolant:** **helium**, cooling **aluminium** solenoid coils — chemically inert, doesn't activate significantly under neutron flux, supports higher operating temperatures than water-based cooling. Lighter and cheaper than Dori's heavy-water/coil setup, at the cost of long-term durability — appropriate for a smaller runabout, not a multi-century flagship.
- **Higher power density** than Dori's design as a result of these tradeoffs.
- **Moderator: a flowing dusty plasma of carbon "macrons"** — engineered microparticles (terminology from real "macron accelerator" literature), more structured than simple dust: **filaments or hollow spheres**, chosen for high surface-area-to-mass ratio. Carbon is a genuine, well-established neutron moderator (as in graphite-moderated reactor designs).
- **The moderator-as-radiator solution (locked — 2026-09-17):** the carbon-macron dust flows through a moderator blanket around/near the fissile core, picking up its heat load **directly and volumetrically** as a physical consequence of doing its moderating job — then flows straight back out as the **dusty-plasma radiator** stream. This eliminates the heat-exchanger interface that is normally the central engineering problem for dusty/liquid-droplet radiator concepts (how to get heat *into* the radiating medium in the first place): here, the dust's heat generation and its radiating role are the same physical process, with no intermediate transfer step at all.
- **Dual use:** when not firing the fission-fragment stream as direct thrust, the same reactor is used as an **extremely power-dense electrical generator**, powering Yume-tan's primary centrifugal tether-rocket drive.
- **Output:** triple-digit GW. Visually: a glowing, sparkly halo of plasma ribbons (the radiator stream itself).

## Notes (not locked)

- Exact charge-collection / power-conversion mechanism for the electrical-generator mode is left open — not required for current plot purposes.

Related: [[Astrassil]] · [[Aelindoriel]] · [[Yume-tan]] · [[Aphrodite]] · [[Nuclear Lightbulb Engines]] · [[Core Premise]]