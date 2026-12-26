# Bearing holders

Edit one [design definition](config/part_details/) and retain its full taxonomy ID. Plate order is explicit. The nested design uses the ordered bearing sizes to recompute its joining positions. Run `python action_make_all.py` to populate, materialise and rebuild. Run `python action_generate_readmes.py` only when geometry, poses and cached assembly renders still match. Check the individual and combined projects with `python working_3mf.py --slice` after printer changes. See [build notes](CATALOGUE_BUILD.md) for verification.
