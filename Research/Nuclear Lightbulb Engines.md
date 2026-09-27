---
type: research
title: Nuclear Lightbulb Engines
researchType: worldbuilding
created: 2026-09-17
modified: 2026-09-26
tags:
  - sailors-of-the-stars/Canon/Locked
---

# Nuclear Lightbulb Engines

Expands the "advanced nuclear lightbulb engines" already locked in [[Core Premise]] as the spaceplane propulsion type — [[Brunnhild]], [[Utsutsu]], and the standing third airframe at [[Aphrodite]].

## Architecture (locked — 2026-09-17)

Closed-cycle gas-core design: fissile material is contained as gas/plasma inside a **transparent vessel** (the "bulb"). Propellant is heated purely by **radiant light** passing through the transparent wall — no direct contact between fuel and propellant. This decouples propellant temperature from the fuel material's own melting point (the limit that caps solid-core designs like NERVA around ~850–900s Isp); the new bottleneck is the transparent wall's survivable temperature, much higher.

**Target performance: ~1600–1800s Isp**, sufficient for practical SSTO spaceplane operation. Sits within the range of real historical closed-cycle lightbulb engineering studies (roughly 1500–3000s depending on design assumptions) — not an invented figure.

## Propellant chain (locked — 2026-09-17)

1. **Feedstock:** refined/cracked hydrocarbon product from [[Aphrodite]]'s biological oils — see [[Aphrodite]] § Resource economics. Loaded as methane (CH₄).
2. **Cracking in the annulus:** CH₄ is thermally cracked early in its passage through the annulus around the bulb, breaking it into **carbon dust and hydrogen**.
3. **Why crack it at all — the seeding problem:** pure hydrogen is nearly transparent to the light radiated through the bulb wall, so it absorbs heat poorly. Historical lightbulb proposals solved this by seeding hydrogen propellant with an opaque particulate (tungsten powder, in period studies) purely to give it something to absorb radiant energy with. **Cracking methane generates that seed material in situ, from the fuel itself** — no separate particulate-injection hardware needed. This also sidesteps liquid-hydrogen's storage problems (very low density, constant boil-off near 20 K); liquid methane (~111 K) is far easier to store for a standing alert posture.
4. **Radiant heating stage:** the carbon-seeded flow absorbs radiant energy from the bulb, heating toward ionisation.
5. **Plasma / microwave heating stage:** once ionised, the flow couples to a **microwave heater** (same physical principle as electron-cyclotron-resonance heating in real fusion plasma research) for further heating with no wall-contact temperature limit at all.
6. **Power source for the microwave stage:** **photovoltaics built into the outer wall of the lightbulb chamber**, harvesting the bulb's own radiant output. A closed internal power loop — no separate power source needed for the second heating stage.
7. **Exhaust:** a **magnetic nozzle** — a physical throat would erode/vaporise at these plasma temperatures, so the magnetic field itself shapes and expands the exhaust (same basic principle as VASIMR's magnetic nozzle).


## Enabling bulb material — fused silica + single-crystal diamond (locked — 2026-09-22)

Bulbs are made of **composite layers of actively cooled fused silica and single-crystal diamond**. The diamond layer provides exceptional thermal conductivity for better cooling. This composite is the enabling technology beyond pure fused silica alone — what makes the closed-cycle lightbulb wall survivable at the operating regime Constantine describes to Lucius (continuous fission plasma ~50,000K contained by composite glass). Belongs in Constantine's explanation in [[01-73 That Night — the Yields]] / [[That Night — the Yields - Notes]]; opened at the end of [[01-72 The Terror Ladder]].

## Notes (not locked)

- No oxidiser anywhere in this system — the reactor is the heat source, not a chemical reaction partner. Do not describe this engine in combustion-engine terms (coking, methalox, etc.).
- Refining raw Aphrodite oil into usable CH₄ feedstock is an industrial step performed by the colonists, not something the biology hands over directly.

Related: [[Aphrodite]] · [[Core Premise]] · [[Brunnhild]] · [[Utsutsu]] · [[Fission Fragment Reactors]]