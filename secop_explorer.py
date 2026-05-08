import requests
import json
from pprint import pprint

BASE_URL = "https://www.datos.gov.co/resource/jbjy-vk9h.json"
APP_TOKEN = "UZ7ZYDNiVRnFCC1MdFNtUrWRU"
HEADERS = {"X-App-Token": APP_TOKEN}


def query(select="*", where=None, group=None, order=None, limit=10, offset=0):
    params = {"$select": select, "$limit": limit, "$offset": offset}
    if where:
        params["$where"] = where
    if group:
        params["$group"] = group
    if order:
        params["$order"] = order
    resp = requests.get(BASE_URL, headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()


def show(title, results):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")
    if isinstance(results, list):
        for i, row in enumerate(results, 1):
            print(f"\n  [{i}]")
            for k, v in row.items():
                print(f"    {k}: {v}")
    else:
        pprint(results)
    print()


# ── Q1: Total de registros ────────────────────────────────────
result = query(select="count(*) AS total")
show("Q1 — Total de registros en la base de datos", result)
