#!/usr/bin/env python3
"""
Score a single Zoho Lead for plausibility (not bot-detection -- reCAPTCHA v2 and
the client-side honeypot/timing guard already handle scripted submissions; see
gk1-energy-site/docs/decisions.md "Lead form spam guard" / "reCAPTCHA v2").
This is a second, independent pass over leads that already made it into Zoho,
looking for data that doesn't add up (e.g. a phone number from a state the zip
code isn't in). It never blocks anything -- it only reports reasons so the
caller can tag the record for human review.

Usage:
    py check_lead_suspicion.py --json '{"phone": "4053221101", "zip": "60540", "email": "cosby3771@gmail.com", "first_name": "Maria", "last_name": "Cosby", "referred_by": "david", "description": "..."}'

Prints a JSON object: {"suspicious": bool, "reasons": [str, ...]}
"""

import argparse
import json
import re
import sys

# NANP area code -> set of US state postal codes it's assigned to.
# Best-effort / not exhaustive (overlay codes, some minor states omitted) --
# this is an advisory signal, not a ground-truth lookup. A code not found
# here is simply skipped (treated as "unknown", not "mismatch").
AREA_CODE_STATE = {
    "201": {"NJ"}, "202": {"DC"}, "203": {"CT"}, "205": {"AL"}, "206": {"WA"},
    "207": {"ME"}, "208": {"ID"}, "209": {"CA"}, "210": {"TX"}, "212": {"NY"},
    "213": {"CA"}, "214": {"TX"}, "215": {"PA"}, "216": {"OH"}, "217": {"IL"},
    "218": {"MN"}, "219": {"IN"}, "220": {"OH"}, "224": {"IL"}, "225": {"LA"},
    "228": {"MS"}, "229": {"GA"}, "231": {"MI"}, "234": {"OH"}, "239": {"FL"},
    "240": {"MD"}, "248": {"MI"}, "251": {"AL"}, "252": {"NC"}, "253": {"WA"},
    "254": {"TX"}, "256": {"AL"}, "260": {"IN"}, "262": {"WI"}, "267": {"PA"},
    "269": {"MI"}, "270": {"KY"}, "272": {"PA"}, "276": {"VA"}, "281": {"TX"},
    "283": {"OH"}, "301": {"MD"}, "302": {"DE"}, "303": {"CO"}, "304": {"WV"},
    "305": {"FL"}, "307": {"WY"}, "308": {"NE"}, "309": {"IL"}, "310": {"CA"},
    "312": {"IL"}, "313": {"MI"}, "314": {"MO"}, "315": {"NY"}, "316": {"KS"},
    "317": {"IN"}, "318": {"LA"}, "319": {"IA"}, "320": {"MN"}, "321": {"FL"},
    "323": {"CA"}, "325": {"TX"}, "330": {"OH"}, "331": {"IL"}, "334": {"AL"},
    "336": {"NC"}, "337": {"LA"}, "339": {"MA"}, "341": {"CA"}, "347": {"NY"},
    "351": {"MA"}, "352": {"FL"}, "360": {"WA"}, "361": {"TX"}, "380": {"OH"},
    "385": {"UT"}, "386": {"FL"}, "401": {"RI"}, "402": {"NE"}, "404": {"GA"},
    "405": {"OK"}, "406": {"MT"}, "407": {"FL"}, "408": {"CA"}, "409": {"TX"},
    "410": {"MD"}, "412": {"PA"}, "413": {"MA"}, "414": {"WI"}, "415": {"CA"},
    "417": {"MO"}, "419": {"OH"}, "423": {"TN"}, "424": {"CA"}, "425": {"WA"},
    "430": {"TX"}, "432": {"TX"}, "434": {"VA"}, "435": {"UT"}, "440": {"OH"},
    "442": {"CA"}, "443": {"MD"}, "458": {"OR"}, "463": {"IN"}, "469": {"TX"},
    "470": {"GA"}, "475": {"CT"}, "478": {"GA"}, "479": {"AR"}, "480": {"AZ"},
    "484": {"PA"}, "501": {"AR"}, "502": {"KY"}, "503": {"OR"}, "504": {"LA"},
    "505": {"NM"}, "507": {"MN"}, "508": {"MA"}, "509": {"WA"}, "510": {"CA"},
    "512": {"TX"}, "513": {"OH"}, "515": {"IA"}, "516": {"NY"}, "517": {"MI"},
    "518": {"NY"}, "520": {"AZ"}, "530": {"CA"}, "531": {"NE"}, "534": {"WI"},
    "539": {"OK"}, "540": {"VA"}, "541": {"OR"}, "551": {"NJ"}, "559": {"CA"},
    "561": {"FL"}, "562": {"CA"}, "563": {"IA"}, "567": {"OH"}, "570": {"PA"},
    "571": {"VA"}, "573": {"MO"}, "574": {"IN"}, "575": {"NM"}, "580": {"OK"},
    "585": {"NY"}, "586": {"MI"}, "601": {"MS"}, "602": {"AZ"}, "603": {"NH"},
    "605": {"SD"}, "606": {"KY"}, "607": {"NY"}, "608": {"WI"}, "609": {"NJ"},
    "610": {"PA"}, "612": {"MN"}, "614": {"OH"}, "615": {"TN"}, "616": {"MI"},
    "617": {"MA"}, "618": {"IL"}, "619": {"CA"}, "620": {"KS"}, "623": {"AZ"},
    "626": {"CA"}, "628": {"CA"}, "629": {"TN"}, "630": {"IL"}, "631": {"NY"},
    "636": {"MO"}, "641": {"IA"}, "646": {"NY"}, "650": {"CA"}, "651": {"MN"},
    "657": {"CA"}, "660": {"MO"}, "661": {"CA"}, "662": {"MS"}, "667": {"MD"},
    "669": {"CA"}, "678": {"GA"}, "681": {"WV"}, "682": {"TX"}, "701": {"ND"},
    "702": {"NV"}, "703": {"VA"}, "704": {"NC"}, "706": {"GA"}, "707": {"CA"},
    "708": {"IL"}, "712": {"IA"}, "713": {"TX"}, "714": {"CA"}, "715": {"WI"},
    "716": {"NY"}, "717": {"PA"}, "718": {"NY"}, "719": {"CO"}, "720": {"CO"},
    "724": {"PA"}, "727": {"FL"}, "731": {"TN"}, "732": {"NJ"}, "734": {"MI"},
    "740": {"OH"}, "743": {"NC"}, "747": {"CA"}, "754": {"FL"}, "757": {"VA"},
    "760": {"CA"}, "763": {"MN"}, "765": {"IN"}, "770": {"GA"}, "772": {"FL"},
    "773": {"IL"}, "774": {"MA"}, "775": {"NV"}, "779": {"IL"}, "781": {"MA"},
    "785": {"KS"}, "786": {"FL"}, "801": {"UT"}, "802": {"VT"}, "803": {"SC"},
    "804": {"VA"}, "805": {"CA"}, "806": {"TX"}, "808": {"HI"}, "810": {"MI"},
    "812": {"IN"}, "813": {"FL"}, "814": {"PA"}, "815": {"IL"}, "816": {"MO"},
    "817": {"TX"}, "818": {"CA"}, "828": {"NC"}, "830": {"TX"}, "831": {"CA"},
    "832": {"TX"}, "843": {"SC"}, "845": {"NY"}, "847": {"IL"}, "848": {"NJ"},
    "850": {"FL"}, "856": {"NJ"}, "857": {"MA"}, "858": {"CA"}, "859": {"KY"},
    "860": {"CT"}, "862": {"NJ"}, "863": {"FL"}, "864": {"SC"}, "865": {"TN"},
    "870": {"AR"}, "872": {"IL"}, "878": {"PA"}, "901": {"TN"}, "903": {"TX"},
    "904": {"FL"}, "906": {"MI"}, "907": {"AK"}, "908": {"NJ"}, "909": {"CA"},
    "910": {"NC"}, "912": {"GA"}, "913": {"KS"}, "914": {"NY"}, "915": {"TX"},
    "916": {"CA"}, "917": {"NY"}, "918": {"OK"}, "919": {"NC"}, "920": {"WI"},
    "925": {"CA"}, "928": {"AZ"}, "929": {"NY"}, "931": {"TN"}, "934": {"NY"},
    "936": {"TX"}, "937": {"OH"}, "940": {"TX"}, "941": {"FL"}, "947": {"MI"},
    "949": {"CA"}, "951": {"CA"}, "952": {"MN"}, "954": {"FL"}, "956": {"TX"},
    "959": {"CT"}, "970": {"CO"}, "971": {"OR"}, "972": {"TX"}, "973": {"NJ"},
    "978": {"MA"}, "979": {"TX"}, "980": {"NC"}, "984": {"NC"}, "985": {"LA"},
    "989": {"MI"},
}

# ZIP3 prefix -> state, standard USPS ranges (subset covering the whole US;
# boundaries are approximate at a few edges, fine for an advisory check).
ZIP3_STATE_RANGES = [
    (6, 9, "PR"), (10, 27, "MA"), (28, 29, "RI"), (30, 38, "NH"), (39, 49, "ME"),
    (50, 59, "VT"), (60, 69, "CT"), (70, 89, "NJ"), (100, 149, "NY"),
    (150, 196, "PA"), (197, 199, "DE"), (200, 205, "DC"), (206, 219, "MD"),
    (220, 246, "VA"), (247, 268, "WV"), (270, 289, "NC"), (290, 299, "SC"),
    (300, 319, "GA"), (320, 349, "FL"), (350, 369, "AL"), (370, 385, "TN"),
    (386, 397, "MS"), (398, 399, "GA"), (400, 427, "KY"), (430, 459, "OH"),
    (460, 479, "IN"), (480, 499, "MI"), (500, 528, "IA"), (530, 549, "WI"),
    (550, 567, "MN"), (570, 577, "SD"), (580, 588, "ND"), (590, 599, "MT"),
    (600, 629, "IL"), (630, 658, "MO"), (660, 679, "KS"), (680, 693, "NE"),
    (700, 714, "LA"), (716, 729, "AR"), (730, 749, "OK"), (750, 799, "TX"),
    (800, 816, "CO"), (820, 831, "WY"), (832, 838, "ID"), (840, 847, "UT"),
    (850, 865, "AZ"), (870, 884, "NM"), (889, 898, "NV"), (900, 961, "CA"),
    (967, 968, "HI"), (970, 979, "OR"), (980, 994, "WA"), (995, 999, "AK"),
]


def zip_to_state(zip_code: str) -> str | None:
    digits = re.sub(r"\D", "", zip_code or "")
    if len(digits) < 3:
        return None
    prefix = int(digits[:3])
    for lo, hi, state in ZIP3_STATE_RANGES:
        if lo <= prefix <= hi:
            return state
    return None


def area_code_states(phone: str) -> set[str] | None:
    digits = re.sub(r"\D", "", phone or "")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10:
        return None
    return AREA_CODE_STATE.get(digits[:3])


GENERIC_EMAIL_LOCAL = re.compile(r"^[a-z]+\d{3,6}$", re.IGNORECASE)


def check(lead: dict) -> dict:
    reasons = []

    zip_state = zip_to_state(lead.get("zip", ""))
    phone_states = area_code_states(lead.get("phone", ""))
    if zip_state and phone_states and zip_state not in phone_states:
        reasons.append(
            f"phone area code suggests {sorted(phone_states)} but zip {lead.get('zip')} "
            f"is in {zip_state} -- number and address don't match"
        )

    email = (lead.get("email") or "").split("@")[0]
    if GENERIC_EMAIL_LOCAL.match(email):
        reasons.append(
            f"email local-part '{email}' looks auto-generated (word + digits)"
        )

    state_field = (lead.get("state") or "").strip().lower()
    if state_field in {"select", "n/a", "--none--"}:
        reasons.append(f"State field left as placeholder ('{lead.get('state')}')")

    referred_by = (lead.get("referred_by") or "").strip()
    if referred_by and " " not in referred_by and referred_by.isalpha() and len(referred_by) <= 12:
        # weak signal on its own -- only counts if paired with something else
        reasons_before = len(reasons)
        if reasons_before > 0:
            reasons.append(f"Referred By is a bare first name ('{referred_by}'), no way to verify")

    return {"suspicious": len(reasons) > 0, "reasons": reasons}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", required=True, help="Lead fields as a JSON object")
    args = parser.parse_args()
    lead = json.loads(args.json)
    print(json.dumps(check(lead)))


if __name__ == "__main__":
    main()
