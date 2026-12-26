# Catalogue build and maintenance

Edit `config/part_details/<OOMP ID>/working.yaml`. Each definition controls one
design, including the order used in the combined projects. The make-all entry
runs `working_populate` to refresh `parts_source`, then `working_oomp` writes
`parts/<OOMP ID>/working.yaml`. Geometry lives in `working_scad.py`. The
`working_books` stage calls `working_pieces` to export the numbered print pieces
and uses the same index for the illustrated steps, PDF links and parts CSV.
The SCAD in a numbered folder imports its adjacent STL for viewing.

Use `python action_generate_readmes.py --markdown-only` on a fresh checkout
to refresh links and navigation from published books. Omit the flag to rebuild
the books locally from matching cached views. This fails if a view needs a render.
Run `python -m playwright install chromium` before `python action_check_viewers.py`.
Add `--live` to check the hosted copies after Pages deployment.

## Rebuild

Install `requirements-catalogue.txt` in the project's configured Python environment.
The existing OOBB library must also be importable. OpenSCAD and Blender are required;
use `OPENSCAD_EXE` and `BLENDER_EXE` when they are not on PATH. Native projects retain
their `solidcraft/config.json` helper and Python configuration.

Run `python action_make_all.py` (equivalent to `python catalogue.py build --populate`). All active source
records are merged synchronously, CAD is generated using the project's recipes,
STLs are exported with checked subprocess results, previews are completed, and only
then are READMEs/navigation generated and validated. A failed export or render
fails the build. OpenSCAD STLs remain enabled where they are the production source.


Use `--filter <OOMP-ID-substring>` for a focused build; unchanged parts stay in the
catalogue. Direct `catalogue.py build` uses existing source records by default.
Use `--native` to additionally run an available native adapter. Legacy Roboclick/
CorelDraw actions are opt-in with `--legacy-actions`; make-all does not launch desktop
automation by default. Existing labels and specialised examples are preserved.

`python working_3mf.py --slice` regenerates the editable per-part and combined P1S projects, then validates each plate with Bambu Studio. The combined projects are in `output/main/` and each part project is in its `parts/<part-id>/` folder. Corner kits use separate frame, hub and bevel-gear plates; enable local support under the gear-facing hub lip.

`python catalogue.py render` refreshes previews and docs. `python catalogue.py docs`
refreshes documentation alone; `python catalogue.py verify` checks coverage, artifact
hashes, PNGs and generated local links. `python working_navigation.py` is compatible
with older navigation callers and generates only text.

`python catalogue.py assembly` regenerates the per-holder assembled/exploded
diagrams, JSON manifests and CSV parts lists, then updates READMEs and validates
the catalogue. Use `--filter 15_depth` for the main 7 × 5 6810 example.
Both `build` and `render` include this assembly stage. `docs` consumes the existing
assembly outputs; run `assembly` first after changing geometry or assembly code.
See [assembly pipeline details](presentation/README.md).

Parts tables use a portable OOMP snapshot. Refresh it from the sibling catalogues
with `python oomp_bom.py --refresh --projects-root C:/gh`, then rebuild assembly
outputs. Names, codes, dimensions and GitHub part links are retained together.
Bearing catalogue links have been verified against their public GitHub pages.

Check screw lengths and the delivered 15 mm recess geometry with:

```powershell
python -m pytest tests/test_assembly.py tests/test_catalogue_refresh.py -q
python -m pytest tests/test_bearing_holders.py -k "joining_recesses_fit_12_mm or all_15_mm_saved_meshes" -q
```

The 9 mm axial joins use 8 mm countersunk screws. The 15 mm joins use 12 mm
countersunk screws with 1.5 mm recesses; tests inspect head/nut access and the
remaining seating shoulders in both generated geometry and production meshes.

## Documentation contract

Root READMEs contain Summary, Details, Parts and Assembly, one example and a link
to the first branching discovery category. They do not enumerate every part or
file. Every part page includes the full OOMP ID, complete YAML details, a preview
where printable geometry exists, and links to folders. Purchased hardware is labelled
explicitly and gets no invented mesh. Existing project instructions are retained in
`PROJECT_GUIDE.md` when present. Text outside generation markers is preserved.

Navigation categories contain README files; terminal records contain README.md,
oomp_id.txt and a byte-identical copy of the canonical 3dpr.stl. Final selection links go directly to the canonical part folder.
The generator refuses to silently remove legacy copied assets: archive those first.

## Rendering and validation

The vendored Blender worker uses the OOBB satin-teal, warm-background studio style
on actual STL geometry, with angled/top views and a measured envelope. It does not
invent details, alter holes or smooth away geometry. Raw views and logs stay under
ignored `build/`; final 1600×1000 sheets and a SHA256 manifest are published.
Cache identity includes geometry, renderer, Blender version, label and sheet code.
Both ASCII and binary STL are accepted. Purchased hardware records are not rendered.

## Storage and Git history

The initial refresh was explicitly authorised to replace history after verification.
Verified worktree archives, hash manifests and original Git bundles are retained
outside this checkout under `C:/gh/_repository_recovery/catalogue_refresh_2026-11-14/`.
They preserve old navigation-only material and uncommitted work. Ignored build and
dependency caches are local and excluded from the published tree.

Normal future updates use ordinary commits. Do not reset history on each build.
Any future reset must preserve current files, all relevant refs, dirty/index changes
and remote-only work, then validate the final tree. Create a parentless commit from
that reviewed tree and publish only with an explicit old-remote-SHA lease. Verify an
independent full clone before expiring old local reflogs or collecting objects.
Do not claim GitHub server storage is reclaimed simply because its branch changed.

[Refresh record](MAINTENANCE.md)

The established plate bodies and the 90-degree extension use an explicit 5 mm
corner radius. The newer nested-bearing plate retains its authored 7 mm radius.
These values prevent a shared-library default change from altering delivered geometry;
the geometry tests compare representative rebuilt meshes with their published STLs.
