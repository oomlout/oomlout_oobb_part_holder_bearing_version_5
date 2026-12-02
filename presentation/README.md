# Bearing-holder assembly pipeline

AI-generated images and instructions. Errors possible.

The main example is the [7 × 5 6810 holder, 15 mm depth](../parts/oobb_part_holder_bearing_6810_bearing_size_7_width_5_height_15_depth/).
All 45 canonical holder pages and their navigation leaves use a per-holder
assembly manifest for the diagram, parts table and CSV. Quantities cover one
holder or adapter. Table entries link to exact OOMP part pages and include the
catalogue's name, short code and nominal technical details. Mating motors, shafts
and mounting hardware without a specified model or length are listed separately.

## Rebuild

Use the existing OOBB Python environment, `requirements-catalogue.txt` and Blender.
Set `BLENDER_EXE` if Blender is not discoverable. Run from any working directory:

```powershell
python C:/gh/oomlout_oobb_part_holder_bearing_version_5/catalogue.py assembly
python C:/gh/oomlout_oobb_part_holder_bearing_version_5/catalogue.py assembly --filter 15_depth
python C:/gh/oomlout_oobb_part_holder_bearing_version_5/catalogue.py verify
```

`assembly.py --force` bypasses the render cache. `catalogue.py build` first
regenerates production CAD; the assembly-only command reads existing production
meshes and never replaces them. Render failures stop documentation generation.
An invalid filter fails rather than selecting another holder.

The example is pinned by `example_id` and `example_image` in `catalogue.json`.
After rebuilding it, refresh only its OOBB base-project thumbnail:

```powershell
python C:/gh/oomlout_oobb_version_5/presentation/scripts/build_project_thumbnails.py --filter bearing-holders
```

## Geometry and inventory

1. `assembly.inventory` reads each canonical `working.yaml` and `3dpr.stl`.
   `restore_print_mesh` separates connected pieces and reverses the production
   print transform: subtract the bed translation and rotate the upper half back
   by 180° around X. The off-centre servo split, double-bearing centres and unsplit
   building-block adapter retain their actual geometry. Piece volume is conserved.
2. Frame/hub quantities come from the connected production pieces. Joining axes
   and captive-nut counts come from `working_scad.get_mounting_layout`, with the
   90-degree extension's additional joins included. Nominal bearing and fastener
   dimensions come from the retained OOMP records in `source_file/assembly_oomp.json`.
3. The bevel corners use the retained component meshes and `layout.json` in their
   existing examples, with the exact transforms and gear phase in `assembly.scad`.
   Their six printed holder pieces and two companion gears are counted separately.
   Gear meshes remain the retained backed-tooth family; do not substitute a newer
   gear with the same historical ID.
4. `presentation/scripts/render_assembly.py` renders assembled and exploded views
   in Blender. The production vertices are unchanged. Teal identifies stationary
   frames, black identifies rotating hubs and companion gears, and grey identifies
   hardware. Yellow is reserved for small spot accents, never whole hubs or other
   substantial components. Views use orthographic cameras and soft lights.
5. `oomp_bom.enrich` resolves the specified hardware to retained catalogue records.
   `publish_sheet` labels both views and adds the hardware quantities and AI notice.
   `catalogue.page` inserts the same manifest's BOM and instructions into canonical
   and navigation READMEs, with paths relative to each page.

Every part folder receives `assembly.png`, `assembly.json` and
`assembly_parts.csv`. Navigation stays text-only and references canonical assets.
Temporary component STLs, raw views and logs stay in ignored `build/assembly`.
The cache includes source hashes, generator and renderer hashes, and Blender's
version. Validation checks source/image hashes, image dimensions, CSV parity and
all generated local links. Existing manual text outside generation markers stays.

## Hardware assumptions

Quantities come from this repository's CAD and existing corner guides; hardware
identity and nominal specifications come from the local OOMP catalogues. The 11
screw, nut, washer and coupler records were checked against GitHub on 16 November
2026: their complete Git blob hashes match the local YAML after LF normalization.
Evidence is retained in `source_file/assembly_oomp_remote_checks.json`.

The nine bearing records come from `../oomp_bearing_version_5`. Their own
`link_github` fields agree with that repository's origin and part folder names.
The user confirmed that this catalogue awaits sync, so the pages deliberately
include those future links and label them accordingly. Their availability is not
claimed to have been verified online.

The two original 12 mm backed bevel gears no longer have active records in the
gear catalogue. Their retained OOMP IDs and geometry parameters come from the
corner examples' `layout.json`; their links open those retained part pages.
Printed frame/hub pieces link to their complete holder record, because they are
components of that print layout rather than separately catalogued OOMP items.

Refresh the snapshot explicitly after changing a source catalogue:

```powershell
python oomp_bom.py --refresh --projects-root C:/gh
python catalogue.py assembly
```

Normal builds use the checked-in snapshot. They do not require the external OOMP
folders or a live network. The snapshot retains source paths, hashes, names,
codes, dimensions and URLs. No motor model, insert or unspecified screw length
is guessed: those application-specific items remain in a separate list and the
complete JSON/CSV inventory.

The 15 mm holder uses six M3 × 12 mm countersunk screws, with both ends inset
1.5 mm. Every 9 mm axial frame/hub sandwich uses M3 × 8 mm countersunk screws,
including the 6704 corner's hubs. With the head seated at the existing outside
face, the tip stops 1 mm short of the opposite face and enters the seated nut.
The corner's transverse seam still takes M3 × 25 mm screws and its gear
connections still take M3 × 30 mm screws. The socket-cap exception
uses a nominal M3 × 10 mm screw in its 12 mm stack, with a recessed 3 mm head.
These specifications do not establish a physical fit.

The 15 mm audit covers both generated recipes and delivered `3dpr.stl`/`true.stl`
meshes. At every frame and hub join, in both head orientations, it checks the
outside access, the recessed head/nut openings and their supporting shoulders.
The current catalogue has one 15 mm record with six joining axes; all passed.

Bearing rings have nominal envelopes; they do not model races or balls.
Illustrative joining screws omit threads and drive sockets. Captive-nut models
are simplified hexagonal rings. Corner fasteners, extension nuts, coupler
hardware and motor interfaces are listed but omitted from the render, as stated
on the affected pages. Corner gear washer quantities assume one under each head
and nut. Servo and coupler screw lengths depend on the mating hardware.

Hub-only motor adapters need an external stationary bearing support. Hubs without
their own joining holes require retention by the mating shaft/interface. The
6704 captive-labelled variant has no fitting captive mounting-nut pockets;
its joining nuts are still required. Physical fit and load capacity are untested.

## Illustrated books and print projects

Run `python working_books.py` after the CAD and assembly inventories are built.
It generates one signature-padded landscape A4 PDF and self-contained HTML
viewer per holder in `parts/<id>/assembly/`. Page 1 is the cover, page 3 is
the printed-parts and OOMP inventory, and the 2 × 2 step grid starts on page 4.
The same build creates the step thumbnails used by the README. Use `--filter <id-fragment>` to rebuild selected holders. The normal `catalogue.py build`
entry point runs this stage after the production meshes and print projects.

The diagrams use the existing assembly inventory and production meshes. The
bevel corners use the retained companion gear meshes and their documented hole
centres; nominal hardware is illustrative and the corner guides explain that
fit, screw protrusion and loading have not been physically verified. The
coupler is the retained nominal OOMP model, with its source and hash recorded in
`source_file/assembly/flange_coupler.json`. Unspecified motor models and mating
screw lengths remain clearly listed as application-specific in the part README.

Run `python working_3mf.py --slice` to rebuild and validate the P1S files. The
combined, paginated set and its README live in `output/main/`; per-design
projects and `plates.yaml` live next to their production meshes. The two bevel
corners use frame, hub and companion-gear plates. Support the gear-facing hub
lip locally as noted on those plates. Bambu Studio must be installed or named
by `BAMBU_STUDIO_EXE` for slicing.

GitHub Pages publishes the tracked self-contained viewers through
`.github/workflows/assembly-viewer.yml`; links in generated READMEs use the
hosted guide. Short-link checks are recorded in `source_file/oomlt_links_verified.json`
and exact bearing-page checks in `source_file/bearing_links_verified.json`.
Verify new identities before adding them to those records.
