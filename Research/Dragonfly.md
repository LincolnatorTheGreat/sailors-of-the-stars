---
type: research
title: Dragonfly
researchType: technology
aliases:
  - Dragonflies
  - Dragonfly drone
created: 2026-09-25
modified: 2026-09-25
tags:
  - sailors-of-the-stars/Book/IV
  - sailors-of-the-stars/Canon/Locked
  - sailors-of-the-stars/Arc/Kyoukas_Hunt
---

# Dragonfly

**Dragonfly** is the ISR / loitering drone (name locked — 2026-09-25; CO-29; see [[Name Roster]]). Four ride in each drone-carrying [[Longinus]] missile's reentry capsule ([[Longinus#The reentry capsule (locked — 2026-09-25; CO-29)|Longinus § The reentry capsule]]); on a report of [[Kyouka]], a Longinus launch puts Dragonflies with thermal cameras overhead within a few minutes, anywhere on the continent ([[Longinus#Longinus — the MRBM system's public job (locked — 2026-09-25; CO-29)|Longinus § Public job]]).

> [!NOTE] Created 2026-09-25 from CO-29 Part 3, in Lincoln's wording and structure.

---

## Dragonfly — the ISR / loitering drone (locked — 2026-09-25; CO-29)

### 3.1 Airframe and propulsion
- Small drone. **Pulse detonation engine** (not a pulsejet; chosen for fuel efficiency) in a **nacelle on top of the fuselage**, on **vibration-isolated** mounts.
- **Wings unfold after release** from the capsule.
- **Recovery by parachute.**
- **Loitering-munition variant:** the parachute is **swapped for a small warhead**.
  - Its autopilot and contrast tracker let it track and **collide with a specified target**, using **simple proportional guidance driven by the gimbal on its contrast-tracking optics**.
  - *(derived — CO-29)* An armed Dragonfly gives up recovery, so each one costs a thermal camera. That makes them used sparingly.
  - *(derived — CO-29)* Strikes happen only on operator designation, consistent with the locked restraint doctrine.

### 3.2 Power
- A **thermal battery fires on release from the capsule**, so the tubes warm up during wing deployment and engine start.
- After release, a **ram air turbine on the tail** takes over. The engine powers the systems **indirectly**, through airspeed.
- *(derived — CO-29)* If the engine flames out, the turbine keeps turning in a glide, so the camera keeps sending.

### 3.3 Flight control
- **Simple analog autopilot built on nuvistors.** Ground commands set heading and altitude to hold.
- Sensors:
  - a **vertical gyro** for attitude
  - a **directional gyro slaved to a flux-gate compass**, with the flux valve in a wingtip
  - a **barometric altimeter and airspeed hold** from pitot-static

  *(This replaces ~~"gyrocompass"~~ in the original spec — superseded — CO-29.)*
- **Position transponder.** The satellite comm network keeps a constant fix on the drone.
- **Design philosophy:** offload as much intelligence and complex electronics as possible to remote controllers, because the enemy has **no EW**.

### 3.4 Sensors
- **Chin gimbal** on **elastomer isolation mounts**, at the opposite end from the engine.
- **Dual field of view**: wide for search, narrow for tracking.
- Contents:
  - **CRT (vidicon) TV camera**
  - **image intensifier tube**
  - **contrast tracker**
  - the **thermal camera** (3.5)
- Remote controls: gimbal slew, contrast-tracker setting, and choice of **TV transmitter channel** (one of several).

### 3.5 Thermal camera — the "bolometer vidicon"
*(Supersedes, in order: ~~the cooled semiconductor detector with its cryostat~~; ~~the wobbling/scanning mirror~~; ~~the single-line array with a rotating mirror~~ — all three superseded — CO-29.)*

- **A 2D microbolometer array as the target of a camera tube**, read by a **scanning electron beam** the same way a TV camera tube reads its target plate.
  - Each microbolometer is a variable resistor. One side is held at a **common applied voltage**. The other side runs **through a via to the back of the die** to a **square aluminum plate** directly behind that pixel.
  - The beam reads each pixel serially from its back plate. **No multiplexers.**
  - The array stares at the scene continuously and the beam visits each pixel once per frame, so the thermal image runs at **full TV frame rate**. **No scanning mirror.**
- **Pixel stack:**
  - alumina membrane
  - **Cr–Al₂O₃ cermet** sensing film (granular metal, high resistance, negative temperature coefficient of roughly −1 to −2 %/K)
  - alumina insulator
  - thin **titanium absorber**, about 377 Ω/sq, electrically isolated from the cermet
  - all of it suspended about **2.5 µm** (a quarter wavelength at 10 µm) above an **aluminum mirror**
  - **alumina** legs anchored on posts over the vias
- **Packaging:** the array sits inside the **tube's own vacuum**, behind a **barium fluoride** infrared window, with **all-reflective optics**.
- **Calibration:** a small shutter flag gives reference frames. Correction is done at the ground station.
- **Fabrication ([[Jīnshū]] on [[Selene]]):** all steps use **flood electron beams and shadow stencils**:
  - e-beam PVD of metal, oxide and co-evaporated cermet
  - **chlorine etching** with a flood e-beam
  - **amorphous carbon** sacrificial supports deposited by e-beam from **acetylene**, which also set the 2.5 µm cavity gap
  - removal of the supports with **microwave oxygen plasma**
- **Materials** come from the lunar regolith: aluminum and alumina from the highlands; chromium and titanium from the mare. Barium and fluorine are shipped up from [[Terra]] (CO-29 Part 5 → [[Jīnshū#Selene vacuum fabs and trace-element uplift (locked — 2026-09-25; CO-29)|Jīnshū § Selene vacuum fabs and trace-element uplift]]).
- **Result:** Dragonfly contains **no semiconductors at all**.

*Note (CO-29 application):* the three superseded thermal-camera designs and "gyrocompass" were never written into the vault; they are recorded struck here so the supersession stays traceable.

### 3.6 Single-channel video
- The TV camera and thermal tube are **aligned on the same gimbal** and **driven from the same sync generator**, so their rasters and line widths match line for line.
- The thermal image travels as **NTSC-style colour (chroma) information** on top of the **monochrome TV signal**. TV and thermal share **one channel**.
- *(derived — CO-29)* The ground display shows the TV picture with the heat tinted over it in false colour. Colour bandwidth (roughly 100–150 points per line) suits the thermal camera's resolution.

### 3.7 Sensors against magic; search method (locked — 2026-09-25; CO-29)
- **Thermal imaging generally sees through glamour and shadow magic**, unless a shadow-augmented glamour has been **specifically adapted** to beat thermal.
- Glamour and shadow concealment are **not complete invisibility**. They behave like **adaptive camouflage that gets better in the dark**.
- The [[Hags|hag]]'s hut uses a **different class of glamour** entirely. This is consistent with the locked hut illusion that blanks a drone sweep ([[05-35 Elves and the Long Hunt#Hag reunion and death|05-35 Elves and the Long Hunt § Hag reunion and death]]).
- **Heat-sealing glamour exists**, but it **seals in body heat** and cannot be held long without causing **heatstroke**.
- [[Thalestris]] gets around this by **dumping her ship-cloak's heat into the ocean**.
- [[Glyke]] can **track body heat like a snake**. She pointed out the thermal weakness **before the pioneer ship arrived**, which led to that improvement.
- *(derived — CO-29)* This explains the locked gap in which Thalestris's fleet defeats orbital ISR at first.
- **Search method:** the thermal camera flags **human-sized body-heat spots**, then zooms in with **TV and thermal** to see whether a visible person is present where the heat is.
- *(derived — CO-29)* Heat with no visible person means active concealment.

---

Related: [[Longinus]] · [[Jīnshū]] · [[Selene]] · [[Kyouka]] · [[05-35 Elves and the Long Hunt]] · [[Thalestris]] · [[Glyke]] · [[Missile Design]] · [[Sasha Veld]] · [[Endgame Locks]] · [[Book IV]] · [[Name Roster]]
