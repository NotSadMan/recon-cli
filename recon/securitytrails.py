import aiohttp
from recon.utils import get_env_var

SECURITYTRAILS_KEY = get_env_var("SECURITYTRAILS_API_KEY")

async def fetch_securitytrails(domains: list[str]) -> list[str]:
    results = []
    headers = {
        'Content-Type': 'application/json',
        'APIKEY': SECURITYTRAILS_KEY
    }
    async with aiohttp.ClientSession(headers=headers) as session:
        for domain in domains:
            try:
                async with session.get(
                    f'https://api.securitytrails.com/v1/domain/{domain}/subdomains?children_only=false&include_inactive=false'
                ) as resp:
                    if resp.status != 200:
                        continue
                    data = await resp.json()
                    subs = data.get('subdomains', [])
                    for sub in subs:
                        results.append(f"{sub}.{domain}")
            except Exception as e:
                print(f"[!] SecurityTrails error for {domain}: {e}")
    return results
