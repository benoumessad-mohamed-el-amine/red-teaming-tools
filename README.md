# Red Teaming Tools — Python Edition

A small, curated set of Python security scripts for **learning offensive techniques and the defenses against them**, in controlled, authorized environments. Each tool is paired with a *Detection & Defense* section, because understanding how an attack looks on the wire is the point.

## ⚠️ Authorized use only

These tools are for **education and authorized security testing only**. Running them against systems or networks you do not own, without explicit written permission, is illegal in most jurisdictions and may result in criminal charges. You are solely responsible for how you use them.

If you are learning, use your own lab: a VM, an isolated network, or a deliberately vulnerable target you control.

## Requirements

- **OS:** Linux (Kali Linux recommended for the wireless tooling)
- **Python:** 3.8+
- **Privileges:** some tools require `sudo`/root
- **Python deps:** `pip install -r requirements.txt`
- **System deps:** `wifi_dos.py` needs the `aircrack-ng` suite; `nmap_vuln_scanner.py` needs `nmap` and, optionally, `searchsploit` (`exploitdb`).

```bash
git clone https://github.com/benoumessad-mohamed-el-amine/red-teaming-tools.git
cd red-teaming-tools
pip install -r requirements.txt
```

## Tools

### `DNS_resolver.py` — DNS & WHOIS reconnaissance
Passive-ish recon: resolves A/AAAA/CNAME/MX/NS/TXT records and can fetch public WHOIS data.

```bash
python3 DNS_resolver.py example.com
python3 DNS_resolver.py example.com --whois
```

**Detection & Defense:** DNS resolution of public records is normal traffic and generally not a reliable attack signal on its own. Defensively, minimize information leaked via TXT/records, and watch authoritative-server logs for enumeration patterns (rapid, sequential queries across many record types or subdomains).

---

### `nmap_vuln_scanner.py` — service discovery + CVE lookup
Wraps `nmap` to discover open TCP ports, fingerprint service versions, grab banners, and cross-reference results against the NVD CVE API (and optionally `searchsploit`).

```bash
python3 nmap_vuln_scanner.py 192.168.56.10
# or set TARGET in a .env file; an optional NVD API_KEY raises rate limits
```

**Detection & Defense:** a full-range `-p-` scan followed by version probes is loud. Blue-team signals: many SYNs to sequential/closed ports from one source, connections to rarely-used ports, and version-probe banner grabs. Mitigations: rate-limit and alert on port scans (e.g. firewall/IDS scan detection), reduce service banners, patch exposed services, and keep an accurate inventory so unexpected open ports stand out.

---

### `sshole.py` — SSH default-credential / reverse-shell demonstration
Demonstrates the classic attack against devices left on **known default credentials** (the infamous jailbroken-iOS `alpine` root password) and how a foothold becomes a reverse shell. Intended purely to illustrate *why default creds are dangerous*.

**Detection & Defense:** this is the highest-value lesson in the repo. Defenses: never ship or leave default credentials; enforce key-based SSH auth and disable password auth; fail2ban / rate-limit auth attempts; alert on repeated auth failures from one source; and monitor for outbound connections from servers to unexpected hosts (the reverse-shell callback). Egress filtering that blocks arbitrary outbound ports stops most reverse shells.

---

### `wifi_dos.py` — WiFi deauthentication (availability attack) demo
Uses the `aircrack-ng` suite to enumerate nearby access points and demonstrate a deauthentication denial-of-service against **your own** wireless network, to show how trivially 802.11 management frames can disrupt availability.

**Detection & Defense:** deauth floods appear as a burst of 802.11 deauthentication/disassociation management frames. Defenses: enable **802.11w (Management Frame Protection)**, which cryptographically protects management frames and defeats classic deauth attacks; use a WIDS/WIPS to alert on deauth storms; and prefer WPA3, where MFP is mandatory.

## Project standards

- PEP 8, clear docstrings, robust error handling
- Prominent authorization disclaimers on anything intrusive
- Every tool documents how to **detect and defend against** the technique it demonstrates

## Contributing

Contributions that improve safety, clarity, or the defensive guidance are especially welcome. New tools should include a usage example and a Detection & Defense section. Please do not submit tooling aimed at mass-targeting, non-consensual use, or evading defenses for malicious purposes.

## Resources

- [Kali Linux Documentation](https://www.kali.org/docs/)
- [OWASP](https://owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework/)
- [NVD — National Vulnerability Database](https://nvd.nist.gov/)

---

**Use responsibly and legally. Always get written authorization before testing any system or network you do not own.**
