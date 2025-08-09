import argparse
import asyncio
from recon.utils import read_domains, save_results
from recon.shodan_api import fetch_shodan_ports
from recon.securitytrails import fetch_securitytrails
from recon.whoisxml import fetch_whoisxml

async def main():
    parser = argparse.ArgumentParser(description="Recon CLI tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_shodan = subparsers.add_parser("shodan", help="Scan domains via Shodan")
    p_shodan.add_argument("-f", "--file", required=True)

    p_sec = subparsers.add_parser("securitytrails", help="Get subdomains from SecurityTrails")
    p_sec.add_argument("-f", "--file", required=True)

    p_whois = subparsers.add_parser("whoisxml", help="Get subdomains from WhoisXML + Shodan scan")
    p_whois.add_argument("-d", "--domain", required=True)

    args = parser.parse_args()

    if args.command == "shodan":
        domains = read_domains(args.file)
        results = await fetch_shodan_ports(domains)
        save_results(results, f"{args.file}_shodan.txt")

    elif args.command == "securitytrails":
        domains = read_domains(args.file)
        results = await fetch_securitytrails(domains)
        save_results(results, f"{args.file}_securitytrails.txt")

    elif args.command == "whoisxml":
        results = await fetch_whoisxml(args.domain)
        save_results(results, f"{args.domain}_whoisxml.txt")

if __name__ == "__main__":
    asyncio.run(main())
