# WoodFlow — Complete User Manual

**Current Version:** `woodflow-v20.88` · **Live App:** `lucacarbonelc.github.io` · **Default Units:** Metric (`MM`)  
**3D Pipeline:** Local browser Three.js + optional free **Hugging Face ZeroGPU** backend (`elpestocontrol/woodflow-3d`)

WoodFlow is a mobile-first woodworking and cabinetmaking Progressive Web App (PWA) for taking a piece from inspiration to shop-ready cut lists, double-border technical drawings, and hardware specs.

---

## Table of Contents

1. [The 6-Tab Lifecycle](#1-the-6-tab-lifecycle)
2. [Library (`Library`)](#2-library-library)
3. [Design Viewport (`Design`)](#3-design-viewport-design)
4. [Move Mode: Select, Multi, Snap, Flush, Rotate & Align](#4-move-mode-select-multi-snap-flush-rotate--align)
5. [Points Mode: Flat Face Push/Pull Resizing](#5-points-mode-flat-face-pushpull-resizing)
6. [Joinery System (8 Joint Types & Explode View)](#6-joinery-system-8-joint-types--explode-view)
7. [Materials (14 Wood Species)](#7-materials-14-wood-species)
8. [Studio (`Studio` — Read-Only Presentation)](#8-studio-studio--read-only-presentation)
9. [Cuts (`Cuts`), Plans (`Plans`) & Shop (`Shop`)](#9-cuts-cuts-plans-plans--shop-shop)
10. [Built-In 3D Models (20 Parametric Schemas)](#10-built-in-3d-models-20-parametric-schemas)
11. [Saving, Reloading & Project State Rules](#11-saving-reloading--project-state-rules)
12. [Updating on GitHub Pages & iOS](#12-updating-on-github-pages--ios)
13. [Version Changelog](#13-version-changelog)

---

## 1. The 6-Tab Lifecycle

```mermaid
flowchart LR
  L["1. Library\nSaved, Built-In & Influences"] --> D["2. Design\n3D Edit, Move, Points, Joinery"]
  D --> S["3. Studio\nRead-Only View + Explode"]
  S --> C["4. Cuts\nCut List & Sheet Layout"]
  C --> P["5. Plans\nB&W Technical Drawings"]
  P --> SH["6. Shop\nHardware, Finishes & Cost"]
```

| Tab | Purpose | Editing Allowed? |
|---|---|---|
| **Library** | Browse **My Saved** projects, **Built-in** templates, **+ New Design** (Blank Canvas), **Scan → 3D**, and **Design Influences & Archive** | Open, save, update, delete, filter, sort |
| **Design** | Full interactive 3D workspace: **Explode**, **Move**, **Points**, **Joinery**, camera presets, `X/Y/Z` axis labels, dimensions, woods | Yes — full editing |
| **Studio** | Clean, read-only presentation view of the finished piece | **No** — view & **Explode/Unexplode** only |
| **Cuts** | Live cut list, sheet optimization, kerf allowance, cost breakdown by species | Read/adjust stock & kerf |
| **Plans** | Printable monochrome double-border shop drawings (`DRAWN BY: LUCA CARBONE`) | Live-synced from 3D model |
| **Shop** | Hardware, finishes, materials shopping checklist, and cost estimate | Select specs |

---

## 2. Library (`Library`)

- **Filters:** `All` · `My Saved` · `Built-in`
- **Sort:** Dropdown to sort saved & built-in items.
- **Top Actions:**
  - **Scan → 3D** — launch photo/scan import workflow (runs through the free HF ZeroGPU pipeline when enabled).
  - **+ New Design** — opens a clean **Blank Canvas** (`1200 × 600 × 750 mm`) directly in **Design** with **Move** mode enabled so you can tap **+ Add** to build piece by piece.
- **Project Actions:**
  - **Open** loads a saved or built-in design and cleanly clears any leftover custom pieces from previous sessions.
  - **×** removes a saved project or hides a built-in template.
- **Design Influences & Archive:** Reference catalog of designers and movements (e.g., Charlotte Perriand, James Krenov, Finn Juhl, George Nakashima, Hans Wegner, Shaker, Mingei, Arts & Crafts).
  - Each work has **Studio 3D** (loads its parametric 3D model), edit/update, and delete controls.
  - When updating an existing saved project or Influence work, **Update** writes dimensions, woods, joinery, `partOffsets`, `partRotations`, `deletedPartIdxs`, `partSculpts`, `addedPieces`, and `pointsMirror`.

---

## 3. Design Viewport (`Design`)

### Camera Presets & Top Row
- **Angles:** `Iso` · `Front` · `Side` · `Top` · `Bot`
- **Primary Mode Pills:**
  - **Explode** — separates parts and reveals joinery pockets, tenons, dowels, dovetails, dados, and dominos.
  - **Move** — opens the Move toolbar for selecting, adding, rotating, aligning, snapping, duplicating, and deleting pieces.
  - **Points** — opens the Points toolbar for flat linear face resizing (Push/Pull).
- **Color-Coded Axis Labels (`X` / `Y` / `Z`):** Displayed in the **Design** viewport outside the front-left floor corner (hidden in read-only **Studio**):
  - **`X`** — Crimson (`#E11D2E`): Left ↔ Right (Width)
  - **`Y`** — Green (`#22C55E`): Down ↔ Up (Height)
  - **`Z`** — Blue (`#3B82F6`): Back ↔ Front (Depth)

### Touch & Mouse Navigation
- **1-finger drag on empty space:** Orbit (keeps your selected piece selected).
- **2-finger pinch / drag:** Zoom and pan (keeps selection intact).
- **Clean tap (`< 7 px` movement) on empty space:** Clears the current selection.

---

## 4. Move Mode: Select, Multi, Snap, Flush, Rotate & Align

### Move Toolbar Reference

| Control | What It Does |
|---|---|
| **+ Add** | Opens the Piece Modeler to add a custom board/part with exact `W × D × H`, wood species, and shape. |
| **Snap** *(toggle ON/OFF)* | **Live magnetic guides while dragging** — gently pulls the piece onto nearby neighbor faces, centers, and the `10 mm` grid. |
| **Multi** *(toggle ON/OFF)* | **Multi-select tool** — when ON, tap pieces to add them or finger-drag a marquee box (`#wfMarqueeBox`) across the screen to select multiple pieces at once. **Unticking `Multi` keeps every selected piece highlighted** so you can orbit on empty space and drag, snap, or delete the whole group together. |
| **Flush** *(one-tap button)* | **Instant zero-gap jump** — immediately moves the active selected piece flush against the nearest visible neighbor face from any distance (respects `AXIS: X / Y / Z / Free`). |
| **Undo / Redo** | Steps backward/forward through piece moves, rotations, snaps, additions, and deletions. |
| **Edit / Duplicate / Delete** | Edit custom piece dimensions/wood, duplicate selected piece (copied pieces are rotatable & sculptable), or delete selected piece(s) in a single undo step. |
| **Reset** | Resets piece transforms in the current session. |

### Axis & Rotation Row
- **AXIS:** `Free` · `X` · `Y` · `Z` — constrains dragging, **Flush**, and fraction **Snap** to the chosen axis.
- **ROT:** Step size (`90°` default, cycles `15° / 45° / 90°`) with **`X+`**, **`Y+`**, **`Z+`** buttons to rotate the selected piece around each axis.

### Fraction & Boundary Align Row (`SNAP X / Y / Z`)
Appears whenever a piece (or multi-selection group) is selected in Move mode:

| Button | Behavior |
|---|---|
| **`1/4` · `1/3` · `1/2` · `2/3` · `3/4`** | Centers the selected piece/group at that exact fraction of the assembly/target span along the active **X**, **Y**, or **Z** axis. Use **`1/2`** to center a horizontal piece right in the middle of a vertical one. |
| **`Edge−` · `Edge+`** | Aligns the selected piece/group flush with the negative or positive outer edge on the active axis. |
| **`Floor`** | Always snaps the bottom (`min.y`) flush to the floor (`Y = 0`) regardless of active axis. |
| **`Top`** | Always snaps the top (`max.y`) flush with the assembly top on **Y** regardless of active axis. |

### Telemetry Bar
Displays the active piece index/label (or group count), live offsets **`ΔX · ΔY · ΔZ mm`**, and rotation **`R x°·y°·z°`**.

---

## 5. Points Mode: Flat Face Push/Pull Resizing

Points mode lets you resize a piece's dimensions directly by dragging its control dots — keeping boards **flat and crisp** instead of warping them into curved shapes:

- **Top Center Dot:** Resizes the entire **top face** flat up or down (uniform height change).
- **Side / Front / Back Edge Dots:** Push or pull the entire flat face straight outward or inward along its axis (thickness/width/depth change).
- **Top Edge / Corner Dots:** Apply clean linear tilt across the top surface.
- **AXIS (`Free` · `X` · `Y` · `Z`):** Lock Push/Pull face resizing and custom pin drags to a single axis (or move freely).
- **Lock:** Locks the camera while dragging dots on touchscreens.
- **Mirror / Single:** Mirrors edits symmetrically across the piece or edits one side only.
- **Undo / Redo / Reset:** Full history for sculpting edits and reset per piece.

---

## 6. Joinery System (8 Joint Types & Explode View)

Select **WHERE** (e.g., `All`, `Seat / Top`, `Legs ↔ Rails`, `Center Rail` depending on model) and choose one of the **8 joint types**:

| Key | Button Label | Full Name |
|---|---|---|
| `none` | **None** | Butt Joint / Glue |
| `dowels` | **Dowels** | Fluted Dowels (`8 mm`) |
| `mortise` | **Mortise** | Mortise & Tenon |
| `dovetail` | **Dovetail** | Through Dovetail |
| `halfLapDovetail` | **Half-Lap DT** | Half-Lap Sliding Dovetail *(manual selection only — never auto-selected)* |
| `box` | **Box Joint** | Box / Finger Joint |
| `dado` | **Dado** | Stopped Dado (`6 mm`) |
| `domino` | **Domino** | Floating Tenon (Domino) |

### Visual Joinery Rules
- **Razor-thin flush pockets:** Mortises, dados, dovetail slots, and box-joint recesses sit flush at `0.0006–0.0012 m` thickness inside mating faces (never protruding outward as raised blocks).
- **Through-mortises:** On the **Saddle Bar Stool** seat and vertical universal mortises, pockets appear flush on **both the top and underside** faces so you can see the mortise go all the way through in Explode view.
- **Dedicated Bar Stool Leg ↔ Rail Joinery:** Front/back/side rails carry dark end-grain tenons extending straight from each rail end, mating with flush dark mortise pockets on the exact inner face of all 4 legs (straight or splayed), with no floating placeholder cubes.

---

## 7. Materials (14 Wood Species)

WoodFlow includes 14 calibrated timber textures and pricing entries:

`walnut` · `whiteOak` · `maple` · `cherry` · `birchPly` · `ebonizedAsh` · `europeanBeech` · `europeanAsh` · `sapele` · `teak` · `iroko` · `wenge` · `padauk` · `douglasFir`

---

## 8. Studio (`Studio` — Read-Only Presentation)

- Displays the piece cleanly with **no editing overlays**: hides `#joineryBar`, `#moveModeToggleBtn`, `#pointsModeToggleBtn`, `#pointsPartsBar`, `#movePartsBar`, and the `X/Y/Z` axis labels.
- Keeps **Explode / Unexplode** and camera orbit/presets active so you can present assembled and exploded views cleanly.

---

## 9. Cuts (`Cuts`), Plans (`Plans`) & Shop (`Shop`)

- **Cuts:** Live cut list calculated from overall dimensions, thickness `T`, kerf allowance, and user-added custom pieces (`addedPieces`). Includes sheet optimization and material cost estimates.
- **Plans:** Print-ready **monochrome black-and-white double-border Shop Paper** sheet (`DRAWN BY: LUCA CARBONE`, no crimson/red accents, no `WOODFLOW` branding on the drawing itself). Projections update live from the 3D model.
- **Shop:** Finish, hardware, and material checklist plus live cost estimate breakdown.

---

## 10. Built-In 3D Models (20 Parametric Schemas)

| Category | Model IDs |
|---|---|
| **Krenov Cabinets** | `krenov_oak_cabinet_in_stand`, `krenov_cabinet_on_stand`, `krenov_wall_shelf` |
| **Finn Juhl** | `finnjuhl_credenza`, `finnjuhl_45_chair`, `finnjuhl_53_sofa`, `finnjuhl_silverware_cabinet` |
| **Charlotte Perriand** | `perriand_bcc_sideboard`, `perriand_meribel_stool`, `perriand_les_arcs_bench` |
| **George Nakashima** | `nakashima_conoid_bench`, `nakashima_minguren_table` |
| **Hans Wegner** | `wegner_dining_table`, `wegner_workshop_stool` |
| **Shaker / Arts & Crafts / Mingei** | `shaker_trestle_table`, `shaker_shop_bench`, `arts_mission_bench`, `mingei_tansu_credenza`, `mingei_tea_shelving`, `bed_frame` |

**Standard Built-In Presets:** `credenza`, `diningTable`, `workbench`, `wallShelf`, `stool` (`Saddle Bar Stool`), `bench`, `cabinet`, `blank` (`Untitled Design`), `imported3D`, `photoMesh`.

---

## 11. Saving, Reloading & Project State Rules

- Every project key is tracked as `${loadedProjectId}|${influenceModelId}|${presetId}` (with `||blank_<timestamp>` used *only* while a Blank Canvas is unsaved).
- Switching to a built-in preset or **+ New Design** runs the key sync **before** rendering so leftover custom pieces from an earlier session never bleed onto the new model.
- All three save/update paths (**Save New**, **Update Library Project**, **Update Influence Work**) persist: `partOffsets`, `partRotations`, `deletedPartIdxs`, `partSculpts`, `addedPieces`, and `pointsMirror`.
- **Automatic Update Rule:** Saving a new design immediately syncs `state.partOffsetsKey` to the new `loadedProjectId` so your pieces never disappear after saving.

---

## 12. Updating on GitHub Pages & iOS

1. Upload **`index.html`** and **`sw.js`** (and optionally **`MANUAL.md`** / **`manual.html`**) to your GitHub Pages repository (`lucacarbonelc.github.io`).
2. Wait ~1 minute for GitHub Pages to publish.
3. On iOS, **swipe-close** WoodFlow completely and reopen it so the Network-First service worker loads the newest cache version (`woodflow-v20.88`).

---

## 13. Version Changelog

| Version | Highlights |
|---|---|
| **`v20.88`** | Copying now preserves the **exact wood/color** (`woodId` + `role`) and places every duplicate **cleanly outside** the assembly (`+140 mm` clear gap). Inline **`SIZE W | D | H | Wood | Shape`** editor now works on **every** selected piece (auto-promoting built-in parts in place). Disabled accidental wavy pin drops on tap in Points mode. |
| **`v20.86`** | **SketchUp-style continuous editing & HUD Axis Compass:** Duplicating any piece now preserves its **Points** sculpted shape endlessly (`ap.sculpt` synced across copy, delete, Undo/Redo, and save/load). Replaced the world-space axis labels with an **always-visible corner `X / Y / Z` orientation compass** (`#wfAxisGizmo`) that stays clear of the model at every zoom level (hidden in Studio). |
| **`v20.85`** | Restored built-in **Finn Juhl Silverware Cabinet (1949)** over stale AI parts (`_preferSculptedBuiltin`) and matched authentic **Oregon Pine (`douglasFir`) / Walnut (`walnut`)** wood palette. |
| **`v20.84`** | Added **`AXIS: Free | X | Y | Z`** row inside **Points** mode so face pushes/pulls and custom pin drags can be locked to a single axis. |
| **`v20.83`** | Fixed stale crimson selection wireframe (`moveHelper`) remaining in the 3D scene after switching pieces/presets, and reset `Multi` toggle cleanly when loading a new piece. |
| **`v20.82`** | Upgraded **Multi** marquee drag to true **crossing/touch selection** — selects every piece whose projected 3D box corners or edges touch or cross the marquee rectangle (not only pieces whose dead center is inside). |
| **`v20.81`** | Restored visible flush through-tenon ends on **assembled** Saddle Bar Stool using exact quadratic saddle-curve height & local slope (no overhang, no buried tenons). |
| **`v20.80`** | Fixed **Saddle Bar Stool** through-mortise alignment: removed duplicate floating top caps when assembled (real through-tenon shows cleanly) and aligned exploded top/underside mortise pockets to exact splayed leg entry coordinates. |
| **`v20.79`** | Unticking **Multi** keeps all multi-selected pieces highlighted so you can orbit on empty space and drag/snap/delete the group together. |
| **`v20.78`** | Removed **Restore Built-ins** button and handler from the **Library** tab. |
| **`v20.77`** | Replaced floating white placeholder cubes on **Saddle Bar Stool** with accurate leg ↔ rail tenons and flush inner-face mortise pockets (straight & splayed legs + center rail). |
| **`v20.76`** | Through-mortises on **Saddle Bar Stool** seat and vertical universal mortises now appear flush on **both top and underside** faces. |
| **`v20.75`** | Fixed leftover `addedPieces` bleeding onto built-in presets and fixed save/reload dropping pieces (`ensureOffsetsKeySync` moved to top of `rebuild3DModel`, `deletedPartIdxs` saved/restored across all paths, `loadedProjectId` synced before `renderAll()`). |
| **`v20.74`** | Replaced bell-curve warping in **Points** mode with crisp flat linear Push/Pull face resizing. |
| **`v20.73`** | Added **Multi** toggle and finger-drag marquee selection box (`#wfMarqueeBox`) with group drag, snap, and single-Undo delete. |
| **`v20.72`** | Added one-tap **Top** align button next to **Floor** in `#moveAlignRow`. |
| **`v20.71`** | Added color-coded camera-facing **`X` / `Y` / `Z`** axis pill labels in Design (hidden in Studio). |
| **`v20.70`** | Selection persists across orbit/pan/pinch in Move mode; clears only on clean tap outside (`< 7 px`). |
| **`v20.69`** | Added missing `10 mm` rear back panel to `krenov_oak_cabinet_in_stand` lower drawer box; enabled Points sculpting on legs & copied/promoted pieces. |
| **`v20.68`** | Added `#moveAlignRow` (`SNAP X / Y / Z`: `1/4`, `1/3`, `1/2`, `2/3`, `3/4`, `Edge−`, `Edge+`, `Floor`). |
| **`v20.67`** | Replaced protruding `3–3.5 mm` mortise/dado blocks with razor-thin flush (`0.0006 m`) dark pockets. |
