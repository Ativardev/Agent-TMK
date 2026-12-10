from app.infrastructure.tmk_countries import coverage_text


def test_coverage_lists_direct_countries_and_regional_members():
    rows = [{"code": "MX", "name": "Mexico"}, {"code": "OA", "name": "OAPI"}, {"code": "AT", "name": "Austria"}]
    text = coverage_text(rows)
    assert "- Direct jurisdictions: Austria, Mexico" in text
    assert "Through OAPI:" in text and "Cameroon" in text
    assert "EUIPO" not in text  # EU not active, so its members are not offered
