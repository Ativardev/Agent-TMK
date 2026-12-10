from app.infrastructure.tmk_countries import count_countries


def test_regional_entries_expand_to_members_without_duplicates():
    rows = [{"code": "MX"}, {"code": "FR"}, {"code": "EU"}, {"code": "OA"}, {"code": "GH"}, {"code": "AP"}]
    # MX + EU 27 (FR inside) + OAPI 17 + ARIPO 20 (GH inside)
    assert count_countries(rows) == 1 + 27 + 17 + 20
