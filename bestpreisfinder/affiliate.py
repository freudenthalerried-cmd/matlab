"""Affiliate-Links je Netzwerk. IDs kommen aus Umgebungsvariablen (nie ins Repo!)."""
import os
from urllib.parse import quote, urlparse, urlencode, parse_qsl, urlunparse

AMAZON_TAG = os.environ.get("AMAZON_TAG")        # z.B. meinshop-21
AWIN_AFFID = os.environ.get("AWIN_AFFID")        # Publisher-ID bei Awin
AWIN_SHOPS = {}                                   # shop-domain -> awin merchant id
for pair in filter(None, os.environ.get("AWIN_SHOPS", "").split(",")):
    dom, mid = pair.split("=")
    AWIN_SHOPS[dom.strip()] = mid.strip()

def build(url, given=None):
    """Feed-Link hat Vorrang (Awin/Tradedoubler liefern fertige Tracking-Links)."""
    if given:
        return given
    host = urlparse(url).netloc.lower().removeprefix("www.")
    if AMAZON_TAG and host.startswith("amazon."):
        p = urlparse(url); q = dict(parse_qsl(p.query)); q["tag"] = AMAZON_TAG
        return urlunparse(p._replace(query=urlencode(q)))
    if AWIN_AFFID and host in AWIN_SHOPS:
        return (f"https://www.awin1.com/cread.php?awinmid={AWIN_SHOPS[host]}"
                f"&awinaffid={AWIN_AFFID}&ued={quote(url, safe='')}")
    return url  # kein Programm -> normaler Link (keine Provision)
