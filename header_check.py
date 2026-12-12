
import requests

SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Content-Security-Policy",
    "Referrer-Policy",
]

def check(url):
    try:
        r = requests.get(url, timeout=10)
    except requests.RequestException as e:
        print(f"error: {e}")
        return

    print(f"\n{url}  ({r.status_code})\n")
    for h in SECURITY_HEADERS:
        if h in r.headers:
            print(f"  [OK]   {h}")
        else:
            print(f"  [MISS] {h}")

for u in ["https://httpbin.org/get", "https://github.com"]:
    check(u)
