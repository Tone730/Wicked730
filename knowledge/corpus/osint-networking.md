# OSINT & networking (public data, own systems)

## DNS
- Records: A/AAAA address, MX mail, TXT (SPF/DKIM/DMARC verification), NS/SOA authority, CNAME alias, SRV services, CAA cert policy.
- DoH resolvers for privacy/consistency; propagation = TTL expiry across resolvers, check several.
- DNSSEC validates chain of trust; SPF/DKIM/DMARC together stop spoofing — check all three.
- Subdomain discovery: certificate transparency logs + resolution of common names (own domains).

## IP / ISP intel
- Geolocation approximate (city-level at best); ASN identifies network operator; BGP via RIPEstat.
- Reverse IP = other domains on same address (shared hosting noise); blocklists (DNSBL) for mail reputation.
- Subnet math: CIDR, network/broadcast, usable hosts; IPv6 expand/compress, no broadcast, SLAAC vs DHCPv6.

## Web intel
- Headers reveal stack/CDN/WAF; security headers grade (CSP, HSTS, X-Content-Type-Options...).
- TLS scan: expiry, issuer, protocol versions, weak ciphers; cert transparency for issuance history.
- Wayback CDX for historical snapshots; robots/sitemap for intended crawl surface.
- Legit boundary: public data + own assets; no private-data aggregation.
