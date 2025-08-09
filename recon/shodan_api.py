import socket

import aiohttp
from recon.utils import get_env_var

SHODAN_API_KEY = get_env_var("SHODAN_API_KEY")

async def fetch_shodan_ports(domains: list[str]) -> list[str]:
    results = []
    async with aiohttp.ClientSession() as session:
        for domain in domains:
            try:
                ip = await resolve_ip_async(domain)
                if not ip:
                    continue
                async with session.get(f"https://api.shodan.io/shodan/host/{ip}?key={SHODAN_API_KEY}") as resp:
                    if resp.status != 200:
                        continue
                    data = await resp.json()
                    for port in data.get("ports", []):
                        results.append(f"{ip}:{port}")
            except Exception as e:
                print(f"[!] Shodan error for {domain}: {e}")
    return results

async def resolve_ip_async(domain: str) -> str | None:
    import asyncio
    loop = asyncio.get_event_loop()
    try:
        return await loop.run_in_executor(None, lambda: socket.gethostbyname(domain))
    except:
        return None
