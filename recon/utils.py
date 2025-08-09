import os
import socket
from dotenv import load_dotenv

load_dotenv()

def read_domains(file_path: str) -> list[str]:
    with open(file_path) as f:
        domains = []
        for line in f:
            domains.extend(line.strip().split(', '))
        return list(set(domains))

def save_results(results: list[str], filename: str):
    results = sorted(set(results))
    with open(filename, 'w') as f:
        for line in results:
            f.write(line + "\n")
    print(f"[+] Saved {len(results)} results to {filename}")

def resolve_domain(domain: str) -> str | None:
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return None

def get_env_var(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing environment variable: {name}")
    return value
