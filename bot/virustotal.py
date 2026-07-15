"""
VirusTotal tekshiruvi (IXTIYORIY).

Agar config'да VT_API_KEY berilgan bo'lsa, silka yoki fayl hash'ini
VirusTotal bazasида tekshiradi. API kaliti bepul olinadi: virustotal.com.

Kalit bo'lmasa yoki xato bo'lsa — None qaytaradi (bot heuristika bilan ishlayveradi).
Stdlib (urllib) ishlatiladi — qo'shimcha kutubxona shart emas.
"""

import json
import base64
import urllib.request
import urllib.error

_API = "https://www.virustotal.com/api/v3"


def _get(path, api_key):
    req = urllib.request.Request(_API + path, headers={"x-apikey": api_key})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _verdict(stats):
    """VT statistikasidan qisqa xulosa yasaydi."""
    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)
    if malicious > 0:
        return True, f"VirusTotal: {malicious} ta antivirus XAVFLI dedi."
    if suspicious > 0:
        return True, f"VirusTotal: {suspicious} ta antivirus shubhali dedi."
    return False, "VirusTotal: xavf topilmadi."


def check_url(api_key, url):
    """Silkani VT'да tekshiradi. (found_bad, izoh) yoki None qaytaradi."""
    if not api_key:
        return None
    try:
        # VT v3'да URL id — base64(url) (paddingsiz).
        url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")
        data = _get(f"/urls/{url_id}", api_key)
        stats = data["data"]["attributes"]["last_analysis_stats"]
        return _verdict(stats)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None  # VT bu silkani hali ko'rmagan
        return None
    except Exception:
        return None


def check_hash(api_key, sha256):
    """Fayl hash'ini VT'да tekshiradi. (found_bad, izoh) yoki None qaytaradi."""
    if not api_key:
        return None
    try:
        data = _get(f"/files/{sha256}", api_key)
        stats = data["data"]["attributes"]["last_analysis_stats"]
        return _verdict(stats)
    except Exception:
        return None
