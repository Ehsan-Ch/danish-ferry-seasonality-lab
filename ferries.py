"""Summarize monthly Statistics Denmark ferry traffic without filling absent reports."""
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEARS = tuple(range(2019, 2026))
MONTHS = tuple(range(1, 13))
TOTAL = "10002"
UNITS = {
    "8005": {"name": "Passenger trips", "source_units": "1,000 passenger trips", "factor": 1000},
    "8020": {"name": "Private cars", "source_units": "private cars", "factor": 1},
}


def annual(months):
    if len(months) != 12:
        raise ValueError("Expected twelve calendar months")
    if any(value is None for value in months):
        return {"total": None, "summer_share": None, "peak": None, "months": months,
                "reported": sum(value is not None for value in months)}
    total = sum(months)
    return {"total": total, "summer_share": round(100*sum(months[5:8])/total, 6) if total else None,
            "peak": months.index(max(months))+1 if total else None,
            "months": months, "reported": 12}


def experiment():
    source = json.loads((ROOT/"data/ferries.json").read_text(encoding="utf-8-sig"))["dataset"]
    dim = source["dimension"]
    axes = ["FÆRGE", "ENHED", "ContentsCode", "Tid"]
    if dim["id"] != axes:
        raise ValueError("Unexpected Statbank axis order")
    labels = [sorted(dim[k]["category"]["index"], key=dim[k]["category"]["index"].get) for k in axes]
    keys = list(product(*labels))
    if len(keys) != len(source["value"]) or list(map(len, labels)) != dim["size"] or labels[2] != ["SKIB33"]:
        raise ValueError("Unexpected Statbank cube shape")
    cube = {}
    for (route, unit, _, time), value in zip(keys, source["value"]):
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError("Invalid ferry observation")
        cube[route, unit, time] = value
    routes = dim[axes[0]]["category"]["label"]
    rows = {}
    for unit in UNITS:
        rows[unit] = {}
        for route in routes:
            rows[unit][route] = {
                year: annual([cube[route, unit, f"{year}M{month:02}"] for month in MONTHS])
                for year in YEARS
            }
    return {"units": UNITS, "years": YEARS, "routes": routes, "total": TOTAL,
            "revision": source["updated"], "series": rows}
