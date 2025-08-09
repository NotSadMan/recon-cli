import aiohttp
from recon.utils import get_env_var
from recon.shodan_api import fetch_shodan_ports

WHOISXML_API_KEY = get_env_var("WHOISXML_API_KEY")

async def fetch_whoisxml(domain: str, include_subdomains: list[str] = None, exclude_subdomains: list[str] = None) -> list[str]:
    """
    Получить список доменов и поддоменов через WhoisXML API
    """
    results = []
    url = "https://domains-subdomains-discovery.whoisxmlapi.com/api/v1"

    payload = {
        "apiKey": WHOISXML_API_KEY,
        "domains": {
            "include": [domain]
        },
        "subdomains": {}
    }

    if include_subdomains:
        payload["subdomains"]["include"] = include_subdomains
    if exclude_subdomains:
        payload["subdomains"]["exclude"] = exclude_subdomains

    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=payload) as resp:
            if resp.status != 200:
                print(f"[!] WhoisXML API error: HTTP {resp.status}")
                return []
            data = await resp.json()

    domains_list = data.get("domainsList", [])
    if not domains_list:
        print("[!] No domains found")
        return []
    return domains_list
