# Web recon scripts

Small Python scripts I wrote while learning web application penetration testing. Each one sends HTTP requests to a target and prints what comes back, so I can read status codes, headers, cookies and allowed methods without clicking through DevTools for every check.

> **Only run these against systems you own or have written permission to test.** They send real requests to whatever host you give them. Running them against a site you don't control is not a grey area.

## What each script does

**http_check.py** — sends a GET request to a URL and prints the status code, plus the redirect chain when the server sends one, so I can see where a link really lands.

**headers_check.py** — prints the response headers and flags the security headers that aren't there: Content-Security-Policy, X-Frame-Options, Strict-Transport-Security, X-Content-Type-Options, Referrer-Policy.

**cookies_check.py** — prints the cookies the server sets and whether each one is marked Secure, HttpOnly and SameSite.

**methods_check.py** — asks the server which HTTP methods it allows and prints the answer, so I can see whether things like PUT, DELETE or TRACE are open.

**recon.py** — runs the four checks above over a list of targets and prints one short summary per target: status code, where it redirects, which security headers are missing, and which methods are allowed. It sends a normal browser User-Agent instead of the default `python-requests` one, because I wanted the responses to look like a browser's.

## Running them

Python 3 with `requests`:

```
pip install requests
python http_check.py https://example.com
```

## Where this comes from

Week 1 of my study plan was HTTP: how a request is put together and what a server sends back. These scripts are the practical part of that week. I'm working towards web application penetration testing, and the scripts and write-ups I finish go up here as I go.

If something in here is wrong or badly written, tell me. I'm still learning.
