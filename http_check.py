import requests

url = "https://github.com/"
r = requests.get(url)

print("Status:", r.status_code)
print("History:", [h.status_code for h in r.history])
print("Final URL:", r.url)
print("Headers:")
for k, v in r.headers.items():
    print("  ", k, ":", v)
print("Cookies:", r.cookies.get_dict())