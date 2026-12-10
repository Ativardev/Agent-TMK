import time

import requests

# Public Metrics set in the tmk-v2 dashboard (countries) and the live law firm count.
PUBLIC_STATS_URL = "https://tmkonnect.com/api/resources/law-firms/stats"
FILING_COUNTRIES_URL = "https://tmkonnect.com/api/catalogs/filing-countries"
CACHE_SECONDS = 10 * 60
FALLBACK = {"countries": 140, "law_firms": 174, "coverage": ""}

# Same member lists as tmk-v2 server/scripts/seed-invention-groupings.mjs (checked 2026-11-19).
REGIONAL_OFFICES = {
    "EU": ("EU Trademark (EUIPO)", {
        "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czech Republic",
        "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "ES": "Spain", "FI": "Finland",
        "FR": "France", "GR": "Greece", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
        "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta",
        "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden",
        "SI": "Slovenia", "SK": "Slovakia",
    }),
    "AP": ("ARIPO", {
        "BW": "Botswana", "CV": "Cabo Verde", "GM": "Gambia", "GH": "Ghana", "KE": "Kenya",
        "LS": "Lesotho", "LR": "Liberia", "MW": "Malawi", "MU": "Mauritius", "MZ": "Mozambique",
        "NA": "Namibia", "RW": "Rwanda", "ST": "Sao Tome and Principe", "SC": "Seychelles",
        "SL": "Sierra Leone", "SD": "Sudan", "SZ": "Eswatini", "UG": "Uganda", "ZM": "Zambia",
        "ZW": "Zimbabwe",
    }),
    "OA": ("OAPI", {
        "BJ": "Benin", "BF": "Burkina Faso", "CM": "Cameroon", "CF": "Central African Republic",
        "KM": "Comoros", "CG": "Congo", "CI": "Cote d'Ivoire", "GA": "Gabon", "GN": "Guinea",
        "GW": "Guinea-Bissau", "GQ": "Equatorial Guinea", "ML": "Mali", "MR": "Mauritania",
        "NE": "Niger", "SN": "Senegal", "TD": "Chad", "TG": "Togo",
    }),
}

_cache = {**FALLBACK, "at": 0.0}


def coverage_text(rows) -> str:
    """Prompt block listing the active jurisdictions and the members of active regional offices."""
    direct = sorted(str(r.get("name") or "").strip() for r in rows
                    if str(r.get("code") or "").upper() not in REGIONAL_OFFICES)
    lines = ["- Direct jurisdictions: " + ", ".join(n for n in direct if n)]
    for row in rows:
        code = str(row.get("code") or "").upper()
        if code in REGIONAL_OFFICES:
            office, members = REGIONAL_OFFICES[code]
            lines.append(f"- Through {office}: " + ", ".join(sorted(members.values())))
    return "\n".join(lines)


def _get_json(url):
    return requests.get(url, timeout=3).json()


def site_facts() -> dict:
    if time.time() - _cache["at"] < CACHE_SECONDS:
        return _cache
    try:
        stats = _get_json(PUBLIC_STATS_URL)
        if int(stats.get("countries_amount") or 0) > 0:
            _cache["countries"] = int(stats["countries_amount"])
        if int(stats.get("law_firms_amount") or 0) > 0:
            _cache["law_firms"] = int(stats["law_firms_amount"])
    except Exception as e:
        print("Could not refresh public metrics:", e)
    try:
        body = _get_json(FILING_COUNTRIES_URL)
        rows = body if isinstance(body, list) else body.get("data", [])
        if rows:
            _cache["coverage"] = coverage_text(rows)
    except Exception as e:
        print("Could not refresh filing countries:", e)
    # Also on failure, so a down endpoint is retried later and not on every message.
    _cache["at"] = time.time()
    return _cache
