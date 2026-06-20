#!/usr/bin/env python3

import requests
import sys
from typing import Optional

def check_api(url: str) -> Optional[str]:
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return f"\033[92m✅ {url} está OK (200)\033[0m"
        else:
            return f"\033[93m⚠️ {url} falló con código {response.status_code}\033[0m"
    except Exception:
        return ""

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: api-health-checker.py <URL1> [URL2 ...]")
        sys.exit(1)
    for url in sys.argv[1:]:
        result = check_api(url)
        if result:
            print(result)
        else:
            print(f"\033[91m🚨 Error al chequear {url}\033[0m")

