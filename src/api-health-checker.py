#!/usr/bin/env python3

import requests
import sys
from typing import Optional

def check_api(url: str) -> Optional[str]:
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return f"✅ {url} está OK (200)"
        else:
            return f"⚠️ {url} falló con código {response.status_code}"
    except Exception as e:
        return f"🚨 Error al chequear {url}: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: api-health-checker.py <URL>")
        sys.exit(1)
    url = sys.argv[1]
    print(check_api(url))

