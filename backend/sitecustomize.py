import os
from pathlib import Path
from urllib.request import getproxies

# Force pip into a local cache on D: and normalize any system proxy to HTTP.
os.environ.setdefault("PIP_CACHE_DIR", str(Path("D:/claudetest/.cache/pip")))
os.environ.setdefault("PIP_NO_CACHE_DIR", "0")

proxies = getproxies()
for key, env_name in [("http", "HTTP_PROXY"), ("https", "HTTPS_PROXY")]:
    proxy = proxies.get(key)
    if proxy and proxy.startswith("https://"):
        proxy = "http://" + proxy[len("https://"):]
    if proxy:
        os.environ.setdefault(env_name, proxy)
        os.environ.setdefault(env_name.lower(), proxy)
