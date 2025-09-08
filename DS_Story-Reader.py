#!/usr/bin/env python3
import requests
from ds_store import DSStore
from io import BytesIO

def read_ds_store_from_url(base_url):
    if not base_url.endswith("/"):
        base_url += "/"

    url = base_url + ".DS_Store"
    try:
        print(f"[*] Downloading {url} ...")
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            print(f"[!] Failed to Download File, status code: {r.status_code}")
            return

        filenames = set()
        with DSStore.open(BytesIO(r.content)) as d:
            for entry in d:
                filenames.add(entry.filename)

        if filenames:
            print("\n[*] Files/Folders Found in .DS_Store:")
            for name in sorted(filenames):
                print(f"- {name}")
        else:
            print("[!] No Data Read From .DS_Store")

    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    base_url = input("URL : ").strip()
    read_ds_store_from_url(base_url)
