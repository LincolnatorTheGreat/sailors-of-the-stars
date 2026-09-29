---
type: research
title: Fission Fragment Reactors
researchType: worldbuilding
created: 2026-09-17
modified: 2026-09-29
tags:
  - sailors-of-the-stars/Canon/Locked
---

# Fission Fragment Reactors

Secondary/auxiliary in-system propulsion for [[Astrassil]] ("Dori"/[[Aelindoriel]]) and [[Yume-tan]], distinct from their primary drives (Astrassil's Orion pulse drive per [[Core Premise]]; Yume-tan's centrifugal carbon-nanotube tether rocket per her own sheet). Used for **highly efficient, lower-thrust maneuvers** in deep space.

## The general concept (locked — 2026-09-17)

Instead of using reactor heat to warm a separate propellant, the **fission fragments themselves** — daughter nuclei flung apart at a meaningful fraction of light speed by the energy of fission — are the exhaust. No separate reaction mass is added, so theoretical Isp is enormous (real proposals: plausibly hundreds of thousands of seconds), at the cost of very low thrust, limited by how many fragments the reactor can actually produce and eject per second.

**The core engineering problem this design has to solve:** fission fragments have an extremely short range inside solid matter — a fragment born inside bulk fuel would normally just slam into surrounding material and thermalise before escaping. The real-world proposed fix is spreading the fissile material impossibly thin (dust, fibre mat, thin coating on fine particles) so a fragment born anywhere has a real chance of reaching a surface and escaping. **A dusty plasma of fissile material is that solution taken to its natural extreme**, and is the shared architecture behind both reactors below.

### Afterburner mode (locked — 2026-09-17)

Both Astrassil's and Yume-tan's FFREs support an **afterburner mode**: spraying additional propellant mass directly into the fission-fragment exhaust stream. The fragments collisionally drag and heat the injected mass — total thrust rises, specific impulse falls, the standard tradeoff of sharing a fixed momentum budget across more total exhaust mass.

**Requires open-cycle operation** — the nozzle vented to space, fragments (genuine fission products) released along with everything else.

### Sealed / closed-cycle generation mode (locked — 2026-09-17)

For pure electrical generation (see each reactor's dual-use note below), the nozzle can instead be **sealed**, capturing all fission fragments internally — no fragments, no radioactive material, vented anywhere. Same underlying open-cycle/closed-cycle distinction as real gas-core nuclear thermal rocket literature (open-cycle designs vent fissile material for performance; closed-cycle "nuclear lightbulb" designs contain it for cleanliness) — see [[Nuclear Lightbulb Engines]] for the spaceplanes' own closed-cycle design.

**Why Yume-tan avoids afterburner mode for takeoff and landing:** doing so would mean venting fission fragments near a surface — a real radiological release near wherever she's operating, which may be inhabited or ecologically sensitive (Terra, Aphrodite, etc.). Instead, for takeoff and landing she runs the FFRE **sealed**, purely for power (charging the tether flywheel — see [[Yume-tan]] § Flywheel power storage), and relies entirely on the tether rockets — mechanically clean, no radiological signature — for actual thrust.

**Staged use:** the tether rockets only need to put her on a **suborbital trajectory**. Once she is clear of the surface and coasting ballistically, the FFRE can safely open to full open-cycle operation (afterburner if extra thrust is needed, or plain high-Isp fragment thrust otherwise) to finish the maneuver — the regime FFREs are actually good at (very high Isp, very low thrust, poor at fighting a gravity well directly, excellent at completing a maneuver from an already-ballistic start).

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


## Fuel sublimation — geometry + dusty-plasma radiation (locked — 2026-09-22)

The concern that fission fuel dust particles could absorb enough energy from the fission fragments born inside them to sublimate is substantially addressed by two mechanisms working in combination.

1. **Geometry mitigation (the primary mechanism):** at nanometer-scale thin films or dust particles, the mean free path of fission fragments is larger than the particle itself — most fragments escape the particle before stopping, depositing the majority of their energy into the propellant stream rather than back into the fuel. The fuel is geometrically near-transparent to its own fission products; self-heating is dramatically reduced before radiative cooling even enters the picture.
2. **Dusty plasma blackbody radiation (the secondary mechanism):** the particles that do get heated have an enormous surface-area-to-volume ratio, and a dusty plasma behaves as a near-blackbody radiator — Stefan-Boltzmann scaling goes as T⁴, so even at high temperatures the radiative cooling rate is substantial. The same property that makes dusty plasmas excellent thermal radiators in astrophysics applies directly here.

The combination of most fragment energy escaping geometrically and the remainder being shed by efficient blackbody radiation makes sublimation a tractable engineering challenge rather than a prohibitive one. This is consistent with real FFRE proposals (Chapline, Forward, and others) which rely on exactly this geometry-plus-radiation combination.

Teaching path: Constantine explains FFRE escalation to Lucius in [[01-73 That Night — the Yields]] / [[That Night — the Yields - Notes]] after the NLB lesson opened at the end of [[01-72 The Terror Ladder]].

## The U-233 economy (locked — 2026-09-28)

*Locked — 2026-09-28.*
- **To maintain the pace of [[Yume-tan]]'s U-233 burning** from all the heavy [[Hestia]] cargo flights, **Dori has to run her breeder reactor at full blast basically all the time, just to breed new fuel fast enough** (§ Astrassil / Aelindoriel — the breeder).
- **They start building large particle accelerators at L1, pointing at molten-lead slurry subcritical reactors, powered by Dori's reactor's surplus electrical power.** This **lets them use the surplus power to make more U-233** for Yume-tan's demand.
- *(derived — not locked)* This is the real accelerator-driven-system (ADS) idea: a proton beam hits a heavy-metal (lead) target, spallation neutrons drive a subcritical blanket, and thorium in the blanket breeds U-233 — no criticality to lose control of; switch off the beam and it stops.

## Jīnshū and Mimir — generator-optimised breeders (locked — 2026-09-28)

*Locked — 2026-09-28.*
- **[[Jīnshū]] and [[Mimir]] also have fission fragment reactors, fully optimised as power generators, with breeding capacity for U-233.** They are **similar in core design to Dori's**, but **not dual-purpose as rockets**.
- **Jīnshū built radiators before building solar panels**, as **much of her inbuilt powerplant's capacity was limited by cooling**.
- **Mimir's cooling:** he is landed **next to the capital's lake in [[Aurelia]]'s wedge**, for **abundant cooling water** — see [[Mimir]].

## Notes (not locked)

- Exact charge-collection / power-conversion mechanism for the electrical-generator mode is left open — not required for current plot purposes.

Related: [[Astrassil]] · [[Aelindoriel]] · [[Yume-tan]] · [[Aphrodite]] · [[Nuclear Lightbulb Engines]] · [[Core Premise]]