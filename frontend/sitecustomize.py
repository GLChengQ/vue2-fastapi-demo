import os
from pathlib import Path

# Keep npm cache and temp files off C: during local installs.
os.environ.setdefault("npm_config_cache", str(Path("D:/claudetest/frontend/.npm-cache")))
os.environ.setdefault("TEMP", str(Path("D:/claudetest/.tmp")))
os.environ.setdefault("TMP", str(Path("D:/claudetest/.tmp")))
for name in ["HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"]:
    os.environ.pop(name, None)
