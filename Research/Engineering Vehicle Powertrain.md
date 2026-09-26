---
type: research
title: Engineering Vehicle Powertrain
researchType: worldbuilding
created: 2026-09-16
modified: 2026-09-26
tags:
  - sailors-of-the-stars/Book/I
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Canon/Open
---

# Engineering Vehicle Powertrain

Used by [[Sasha Veld]]'s engineering and armoured vehicles (see [[Book I Outline]] ch. 61, where the smith narrates the engine designs).

## Design (locked — 2026-09-16)

**Prime mover.** A **Tesla (boundary-layer) turbine**.
- Its disks are **thin, flexible sheet metal**, **embossed with bumps** that keep them separated while letting them **flex and warp freely**.

**Pressure source.** **Helical pulse detonation engines**.
- Their exhaust passes through **high-expansion de Laval nozzles**, giving the gas a **high tangential velocity** into the turbine.

**Bearings.** **Air / steam bearings.**

**Generator.** The turbine is **direct drive** to an **AC generator**, with no geared transmission at turbine speed (thousands of RPM).
- **Rotor excitation** is **contactless**: secondary **induction coils on the shaft** with a **different pole count** from the main rotor coils.
- By that pole wiring, the rotor's **rotating magnetic field spins backwards** relative to the shaft, which **lowers the output AC frequency** to something manageable.

**Why a Tesla turbine (locked — 2026-09-16).** Boundary-layer friction scales with relative velocity, so very high-velocity inlet gas suits a Tesla turbine; this application is close to its ideal case.

**Noise (locked — 2026-09-16).** The detonations pass through the turbines, which muffle them significantly, but the engines are still far from a quiet whine.

**Cooling and steam (locked — 2026-09-16).**
- A small **water sprayer in the nozzle** cools the exhaust (water injection).
- The PDE **nozzle throat is water-cooled**. The resulting **steam pressurises the steam bearings**.
- From a cold start, a **heating flame** starts the boiling, then shuts off once steady operation is under way.

**Exciter as built (locked — 2026-09-16).**
- A **single stationary set of magnets** surrounds the shaft-mounted exciter coils, which generate their own rotating field from rotation.
- **The stationary magnets are electromagnets** (locked — 2026-09-16), regulated through a **variac** and a **full-bridge rectifier**. This gives adjustable excitation, and so adjustable output voltage.
- The pole-count wiring makes the main rotor's field run backwards relative to the shaft.
- The power loss is accepted: **"the alternative is no engine."**

**Electrified hull (locked — 2026-09-16).** A transformer can generate **very high voltage** to **electrify the hull** if the vehicle is swarmed by infantry.
- *Engineering note (not locked):*
  - Tracks and wheels ground the chassis, so the electrified surface must be **outer panels insulated from the chassis**, with the ground as the return path through the attacker. The crew compartment must stay isolated.
  - A **pulsed, current-limited** output, like an electric-fence charger, would repel or stun rather than kill. That would suit the mercy-battle doctrine. Whether it is lethal: OPEN.

**Other uses (locked — 2026-09-16).**
- **Tesla-type disk pumps** drive the **water cannons and flamethrowers**.
- **Trucks** are built with this powertrain for **transport and logistics**.

**Traction.** **3-phase AC induction motors** at the tracks, wheels, or **screws** (screw-propelled drive for soft, extremely difficult terrain).
- They often use only a **single gear reduction**, at much lower speed.

## Notes (not locked)

- **Real antecedent for the excitation trick:** the "cascade" or "concatenated" induction machine, and the modern brushless doubly-fed machine. Two windings with different pole counts on one shaft behave like a machine with a larger effective pole count, lowering the frequency per RPM. Power divides between the two sections roughly in proportion to their pole counts, so the shaft exciter must be rated for a substantial share of output power.
- **Exciter physics (for accuracy):**
  - Exciter coils turning past stationary magnets with pole count p_e feed the main rotor winding (pole count p_m) in reverse phase sequence. The stator then sees an effective pole count of about p_m − p_e, which lowers output frequency.
  - The rotor-circuit power circulates through the exciter, so the loss appears as heat in both sections.
  - Excitation is adjustable because the stationary magnets are DC electromagnets (locked). The variac can draw from the generator's own output once running; a battery or the starter circuit covers a cold start.
  - **Rectifier parts:** selenium or copper-oxide rectifiers were buildable in the 1920s–30s and suit local production. Silicon diodes would be dropped from orbit.
- **Disk pumps:** Tesla-type disk pumps are real and handle viscous or abrasive fluids gently, which suits thickened incendiary fuel.
- **Water logistics:** water injection and steam bearings consume water, so supply trucks or condensers are part of the vehicles' logistics.
- **Engineering concerns worth addressing on the page:**
  - Detonation-exhaust temperature against thin disks, now addressed by nozzle water injection.
  - Disk flutter and resonance (centrifugal stiffening helps at speed).
  - Clean gas supply for the bearings.
- **Industrial rule:**
  - Stamped, embossed sheet-metal disks, copper windings and laminated cores suit local bulk production.
  - Bearing clearances and detonation initiation or valving are the likely precision parts.
- **Precedents for electric transmission:** diesel-electric locomotives and petrol-electric armoured vehicles. Screw-propelled vehicles also existed.

## Attachments (locked — 2026-09-16)

The engineering and armoured vehicles carry many attachments in the spirit of **Hobart's Funnies** (the British 79th Armoured Division's specialised vehicles), because ancient warfare involved a great deal of **ground preparation**.

- **Flails**, like the Sherman Crab: **howling, spinning iron chains** with **fist-sized balls**, turning fast enough to **blur**. From a premodern infantry perspective, a genuinely terrifying enemy to face.
- **Dozer blades** (already locked: the mole at the capital).
- **Water cannons / flamethrowers** (already locked).

### Notes (not locked)

- **Historical analogues** worth borrowing:
  - Fascine carriers, to fill Roman ditches (*fossa*).
  - Bridge-layers and ramp vehicles.
  - Carpet-layers for soft ground.
  - Flails or rollers to clear caltrops, stake-pits (*lilia*) and palisades.
  - Hobart's Churchill AVRE carried a short demolition mortar against fortifications, a cousin of the [[Book I]] Ram's Horn.

### Use against the capital's mercenaries (locked — 2026-09-16)

- The **flails** and **flamethrowers** are used against the **mercenary legions defending the capital**.
  - This is consistent with the moral ladder: mercenaries are destroyed; house legions are spared.
- **Sasha's special delivery:** **rocket artillery that launches barbed wire**, so a fire mission can remotely reshape the battlefield.
- **The Crabs (flails)** and **Bobbins** open paths through the deployed wire.
  - *Engineering note (not locked):* historically, flails cut and cleared wire, while Bobbins laid mat roadways. So flails break the wire, and Bobbins lay a crossing over the flattened wire and soft ground.
- **Placement (locked — 2026-09-16):** part of the siege chapter ([[Book I Outline]] ch. 63), **before the mole**.
- **POV (locked — 2026-09-22 Cycle 20):** [[Gnaeus Petronius]] — the already-locked ch. 63 mercenary legionary POV now named ([[Book I Outline]] ch. 63). **Name not spoken in Book I.** Supersedes Appendix A OPEN "Mercenary POV."

Related: [[Sasha Veld]] · [[Book I]] · [[Book I Outline]] · [[Appendix A]]

## Trucks and cargo zeppelins (locked — 2026-09-18)

- **Trucks** are built with this powertrain for transport and logistics (the already-locked line~~, now dramatised in the march on the capital — see [[Colonial Side]] § Book I — the march on the capital~~ — superseded — CO-30).
  - **The thunder run uses land trains, not trucks (locked — 2026-09-26; CO-30).** Engines can't yet be mass-produced, so the colonists build a few bigger engines and land trains. See [[Land Trains#Land trains and the thunder run (locked — 2026-09-26; CO-30)|Land Trains § Land trains and the thunder run]].
  - *(derived — CO-30)* Individual trucks follow once engines are mass-produced, in [[Book II]].
- **Unmanned hydrogen cargo zeppelins** use the same Tesla-turbine/PDE engine family — lightweight, gearbox-free, a natural fit for airships (no new engine invented). They carry the logistics chain that sustains 100 mi/day on the thunder run.
- Hydrogen-lifted; the envelope is the vulnerability (see [[Richter]] § Thunder-run medevac escort and the wyvern-order contest).

## Land trains — pointer (locked — 2026-09-26; CO-30)

- A **tractor** at the head supplies **3-phase power** to about **a dozen trailing wagons** with **electrically powered wheels**. One engine powers a dozen vehicles for strategic transport.
  - *(derived — CO-30)* It uses this powertrain (PDE → Tesla turbine → AC generator → 3-phase induction motors) with the cables run further back. Precedent: the LeTourneau Overland Train.
- Wagons carry **lead-acid batteries** for **limited movement when uncoupled**. The tractor recharges them when coupled.
- The wagon's electrical system powers **ignition coils for arc lighters** and the swivel gun's **electric soldering-iron** touchhole igniter.
- The specialist engineering vehicles (Crabs, Bobbins, dozers, bridgelayers) keep their own engines ([[Book I Outline]] ch. 61).
- The **Albatross** loitering bomber's powerplant is the same family: a Tesla turbine driven by PDEs, direct-driving the propeller shaft through one gear reduction ([[Air Arm#2.2 Albatross — loitering bomber (Books III–IV)|Air Arm § 2.2 Albatross]]).

Full lock: [[Land Trains#Land trains and the thunder run (locked — 2026-09-26; CO-30)|Land Trains § Land trains and the thunder run]].
