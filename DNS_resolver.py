#!/usr/bin/env python3
"""DNS reconnaissance helper.

Resolves common DNS record types for a domain and optionally fetches public
WHOIS information. For authorized reconnaissance and educational use only.
"""

import argparse
import sys

import dns.resolver
import requests
from bs4 import BeautifulSoup

RECORD_TYPES = ["A", "AAAA", "CNAME", "MX", "NS", "TXT"]


def resolve_domain(domain):
    """Print common DNS records for the given domain."""
    for record_type in RECORD_TYPES:
        try:
            answers = dns.resolver.resolve(domain, record_type)
            print(f"{record_type} records for {domain}:")
            for rdata in answers:
                print(f"  - {rdata.to_text()}")
        except dns.resolver.NoAnswer:
            print(f"No {record_type} record found for {domain}.")
        except dns.resolver.NXDOMAIN:
            print(f"Domain {domain} does not exist.")
            return
        except Exception as exc:  # noqa: BLE001 - surface any resolver error
            print(f"Error resolving {record_type} record for {domain}: {exc}")


def scrape_whois(domain):
    """Best-effort fetch of public WHOIS information for the domain."""
    url = f"https://www.whois.com/whois/{domain}"
    try:
        response = requests.get(
            url, headers={"User-Agent": "dns-recon/1.0"}, timeout=10
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"Could not fetch WHOIS information for {domain}: {exc}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    whois_info = soup.find("pre", class_="whois-data")
    if whois_info:
        print(f"\nWHOIS information for {domain}:\n{whois_info.get_text().strip()}")
    else:
        print(f"Could not locate WHOIS information for {domain}.")


def main(argv=None):
    parser = argparse.ArgumentParser(description="DNS reconnaissance helper")
    parser.add_argument("domain", help="Domain to resolve, e.g. example.com")
    parser.add_argument(
        "--whois",
        action="store_true",
        help="Also fetch public WHOIS information",
    )
    args = parser.parse_args(argv)

    print("=" * 15 + " DNS Resolver " + "=" * 15)
    resolve_domain(args.domain)
    print("=" * 44)

    if args.whois:
        scrape_whois(args.domain)


if __name__ == "__main__":
    sys.exit(main())
