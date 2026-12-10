import time

import requests

FILING_COUNTRIES_URL = "https://tmkonnect.com/api/catalogs/filing-countries"
CACHE_SECONDS = 6 * 60 * 60
FALLBACK_COUNT = 147

# Same member lists as tmk-v2 server/scripts/seed-invention-groupings.mjs (checked 2026-11-19).
REGIONAL_MEMBERS = {
    "EU": "AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK",
    "AP": "BW CV GM GH KE LS LR MW MU MZ NA RW ST SC SL SD SZ UG ZM ZW",
    "OA": "BJ BF CM CF KM CG CI GA GN GW GQ ML MR NE SN TD TG",
}

_cache = {"count": FALLBACK_COUNT, "at": 0.0}


def count_countries(rows) -> int:
    """Countries covered by the active filing list, with EU/ARIPO/OAPI expanded to their members."""
    codes = set()
    for row in rows:
        code = str(row.get("code") or "").upper()
        codes.update(REGIONAL_MEMBERS[code].split() if code in REGIONAL_MEMBERS else [code])
    codes.discard("")
    return len(codes)


def trademark_country_count() -> int:
    if time.time() - _cache["at"] < CACHE_SECONDS:
        return _cache["count"]
    try:
        body = requests.get(FILING_COUNTRIES_URL, timeout=3).json()
        rows = body if isinstance(body, list) else body.get("data", [])
        count = count_countries(rows)
        if count:
            _cache["count"] = count
    except Exception as e:
        print("Could not refresh trademark country count:", e)
    # Also on failure, so a down endpoint is retried later and not on every message.
    _cache["at"] = time.time()
    return _cache["count"]
