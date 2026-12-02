from app.services.rules.contracts import RefClass


def test_ref_class_desc_defaults_to_none():
    assert RefClass(key="srd-2024_rogue", name="Rogue").desc is None


def test_ref_class_desc_round_trips():
    rc = RefClass(key="srd-2024_thief", name="Thief", subclass_of="srd-2024_rogue", desc="Fast hands.")
    assert RefClass(**rc.model_dump()).desc == "Fast hands."
