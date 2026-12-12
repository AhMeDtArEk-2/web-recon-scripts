
import requests

SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Content-Security-Policy",
    "Referrer-Policy",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

TARGETS = [
    "https://httpbin.org/redirect/2",
    "https://example.com",
    "https://www.wikipedia.org",
    "https://httpbin.org",
    "https://github.com",
]


def recon(url):
    print(f"\n{'=' * 50}")
    print(f"TARGET: {url}")
    print(f"{'=' * 50}")

    try:
        r = requests.get(url, timeout=10, headers=HEADERS, allow_redirects=True)
    except requests.RequestException as e:
        print(f"error: {e}")
        return

    print(f"\n[STATUS]  {r.status_code}")
    print(f"[FINAL]   {r.url}")

    if r.history:
        print(f"\n[REDIRECTS] {len(r.history)}")
        for h in r.history:
            print(f"  {h.status_code}  {h.url}")
    else:
        print("\n[REDIRECTS] none")

    if not (200 <= r.status_code < 300):
        print(f"\n[WARN] status {r.status_code} - header analysis is not meaningful here")
        return

    print("\n[SECURITY HEADERS]")
    missing = []
    for h in SECURITY_HEADERS:
        if h in r.headers:
            print(f"  [OK]   {h}")
        else:
            print(f"  [MISS] {h}")
            missing.append(h)

    print(f"\n[SUMMARY]  {len(missing)} of {len(SECURITY_HEADERS)} missing")

    try:
        o = requests.options(url, timeout=10, headers=HEADERS)
        if o.status_code >= 400:
            print(f"\n[METHODS]  refused (status {o.status_code})")
        else:
            print(f"\n[METHODS]  {o.headers.get('Allow', 'no Allow header')}")
    except requests.RequestException:
        print("\n[METHODS]  could not connect")


if __name__ == "__main__":
    for t in TARGETS:
        recon(t)
