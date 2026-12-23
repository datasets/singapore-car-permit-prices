"""Build data/coe-auctions.csv and data/coe-yearly.csv from the Land Transport Authority's
"COE Bidding Results / Prices" on data.gov.sg. Standard library only."""
import csv, json, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCE = "d_69b3380ad7e51aff3a7dcc84eba52b8a"
URL = f"https://data.gov.sg/api/action/datastore_search?resource_id={RESOURCE}&limit=5000"
UA = "DataHub (+https://datahub.io)"
FIELDS = {"quota": "permits_offered", "bids_received": "bids_received", "bids_success": "bids_successful", "premium": "price_sgd"}

# Two slips in the source file. LTA's own yearly results PDF gives the second value. Each fix
# applies only while the source still shows the first value.
FIXES = {("2010-01", 2, "D", "premium"): (20090, 852),
         ("2010-02", 1, "B", "quota"): (1154, 693)}


def covers(cat, month):
    """What the category covered at that auction (LTA's definitions; ISO months compare as text)."""
    if cat == "A":
        if month < "2014-02":
            return "Cars up to 1600 cc, and taxis" if month < "2012-08" else "Cars up to 1600 cc"
        if month < "2022-05":
            return "Cars up to 1600 cc and 97 kW"
        return "Cars up to 1600 cc and 97 kW; electric cars up to 110 kW"
    if cat == "B":
        if month < "2014-02":
            return "Cars above 1600 cc"
        if month < "2022-05":
            return "Cars above 1600 cc or 97 kW"
        return "Cars above 1600 cc or 97 kW; electric cars above 110 kW"
    if cat == "E":
        return "Any vehicle" if month < "2017-05" else "Any vehicle except motorcycles"
    return {"C": "Goods vehicles and buses", "D": "Motorcycles"}[cat]


def fetch(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError:
            raise  # a refusal is an answer: do not retry it
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    data = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else fetch(URL)
    assert data["success"], "the API reported a failure"
    result = data["result"]
    names = {f["id"] for f in result["fields"]}
    assert names == {"_id", "month", "bidding_no", "vehicle_class", *FIELDS}, f"columns changed: {names}"
    records = result["records"]
    assert len(records) == result["total"] >= 2005, f"{len(records)} of {result['total']} rows"

    rows = []
    for r in records:
        month, rnd, cat = r["month"], int(r["bidding_no"]), r["vehicle_class"].removeprefix("Category ")
        assert cat in "ABCDE" and len(cat) == 1 and rnd in (1, 2) and len(month) == 7, r
        v = {k: int(r[k].replace(",", "")) for k in FIELDS}
        for k in FIELDS:
            wrong, right = FIXES.get((month, rnd, cat, k), (None, None))
            if v[k] == wrong:
                v[k] = right
        assert 0 < v["bids_success"] <= v["quota"] and v["bids_success"] <= v["bids_received"] and v["premium"] > 0, r
        rows.append({"month": month, "round": rnd, "category": cat, "category_covers": covers(cat, month),
                     **{new: v[old] for old, new in FIELDS.items()}})
    rows.sort(key=lambda r: (r["month"], r["round"], r["category"]))
    keys = {(r["month"], r["round"], r["category"]) for r in rows}
    auctions = sorted({k[:2] for k in keys})
    assert len(keys) == len(rows) == 5 * len(auctions), "each auction needs one row for each of the five categories"
    assert auctions[0] == ("2010-01", 1)
    months = {m for m, _ in auctions}
    last = auctions[-1]
    want = {(f"{y}-{m:02d}", n) for y in range(2010, int(last[0][:4]) + 1) for m in range(1, 13) for n in (1, 2)}
    want = {a for a in want if a <= last and a[0] not in ("2020-04", "2020-05", "2020-06")}
    assert set(auctions) == want, f"auctions missing or unexpected: {set(auctions) ^ want}"
    assert not months & {"2020-04", "2020-05", "2020-06"}

    yearly = []
    for year in sorted({m[:4] for m in months}):
        for cat in "ABCDE":
            g = [r for r in rows if r["month"][:4] == year and r["category"] == cat]
            p = [r["price_sgd"] for r in g]
            yearly.append({"year": year, "category": cat, "auctions": len(g),
                           **{c: sum(r[c] for r in g) for c in ("permits_offered", "bids_received", "bids_successful")},
                           "average_price_sgd": (2 * sum(p) + len(p)) // (2 * len(p)),
                           "lowest_price_sgd": min(p), "highest_price_sgd": max(p)})
    write("coe-auctions.csv", list(rows[0]), rows)
    write("coe-yearly.csv", list(yearly[0]), yearly)
    print(f"{len(rows)} rows, {len(auctions)} auctions, {auctions[0]} to {last}; {len(yearly)} year rows")


if __name__ == "__main__":
    main()
