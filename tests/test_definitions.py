"""Exercise the make-all inputs without running a CAD export."""
import yaml
import catalogue
import working_oomp
import working_oomp_populate


def test_all_designs_round_trip(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    options = working_oomp_populate.main()
    working_oomp.main(catalogue_only=True, root=tmp_path)
    published = {folder.name: part for folder, part in catalogue.records()}
    assert len(options) == len(published)
    assert {item["id"] for item in options} == set(published)
    for folder, part in catalogue.records(tmp_path):
        key = folder.name
        relative = "parts_source/" + key + "/working.yaml"
        source = yaml.safe_load((tmp_path / relative).read_bytes())
        assert source == yaml.safe_load((catalogue.ROOT / relative).read_bytes()), key
        assert part["oobb_details"] == published[key]["oobb_details"], key
