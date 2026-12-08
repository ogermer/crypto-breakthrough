# How recommendations changed

Status: 8 December 2026. Source keys point to [sources.md](sources.md).

## Overview: before and after

| Area | Before (Nov 2026) | After (Dec 2026) |
|---|---|---|
| Key exchange (TLS) | Hybrid X25519MLKEM768 recommended, X25519 or P-256 as the classical fallback | X25519MLKEM768 **now**. Without hybrid, **P-384** instead of X25519/P-256 (Mozilla, NSA) |
| CA keys (Web PKI) | P-256, P-384, RSA-2048+ all accepted | **No P-256** in the chain from 15 Mar 2027 (Chrome, Edge). Windows removes P-256 roots on 23 Feb 2027 |
| Server/leaf keys | P-256 the default (≈ 51 % of new certificates) | Move away from P-256 is "strongly encouraged". **P-384** or **RSA-3072+**. Not yet enforced |
| ACME client defaults | Certbot and others: P-256 | Let's Encrypt recommends **P-384** / **RSA-3072** as defaults |
| Reference standard | "Some modern algorithm" | **CNSA 1.0** as a floor: P-384/P-521, RSA-3072+ (Chrome, Edge, NSA) |
| PQ deadline | NIST IR 8547: deprecate 2030, disallow 2035 | NIST: "aggressively accelerate", **new timeline soon** |
| PQ authentication | Experimental, later | **Merkle Tree Certificates** from early 2027 (Chrome, Edge, LE, GTS, Cloudflare) |
| Corporate PQ migration | Plan for 2030+ | AI labs: **H1 2027**. Cloudflare: **end of 2027**. NSA: "immediately" for national security systems |
| ML-KEM / ML-DSA | Recommended | **Still recommended.** The lattice attack is not practical (CIRG, NIST) |
| Parameter choice | Smallest level is fine (ML-KEM-512/768) | CIRG: **highest level the application can support** |
| Diversity | One PQ family | CIRG: **hybrids built on different mathematics**, standardise more diverse schemes |
| Disclosure | Unregulated | CIRG: AI labs should share what they tried and what resisted. Labs restrict methods, and the NSA asks them to pause (reported) |

## By actor

### NSA, CISA, ONCD (US government): 1–2 Dec
- National security systems: **immediately** accelerate the PQC transition.
- Inventory: record algorithms for key exchange, signatures and certificates, and flag everything not in CNSA 1.0/2.0
  (e.g. curves other than P-384/P-521, EdDSA, DSA, deprecated DH groups, pairings).
- Hybrid key exchange per RFC 10024. RSA-3072 or P-384 for roots (2048 only for legacy).
- Prioritise firmware signing and hardware roots of trust. Require CNSA 2.0 in new purchases (1 Jan 2027).
- Industry: "expeditiously upgrade". There is no immediate widespread threat.
Sources: [S9][S10][S11][S12]

### NIST: 3 Dec
- Confident in FIPS 203/204/205.
- "Aggressively accelerate" the PQC transition.
- Re-evaluate how long quantum-vulnerable algorithms stay adequate. A **more aggressive deprecation timeline** is coming.
Source: [S13]

### CIRG: 30 Nov (lattice result)
1. Continue the PQC transition.
2. Choose the highest security level each application can support.
3. Use hybrids built on different mathematics.
4. Build crypto-agile systems so schemes can be replaced quickly.
5. NIST and others: standardise diverse public-key schemes, even at some cost in efficiency.
Also: AI labs should share findings, including failed attempts.
Source: [S21]

### Google Chrome: 3 Dec
- Distrust P-256 CA keys from 15 Mar 2027 (full-page warning).
- Replace with a CA without P-256, ideally CNSA 1.0.
- Move server keys off P-256, and enable X25519MLKEM768.
- Prepare for Merkle Tree Certificates.
Source: [S1]

### Microsoft: 4 Dec
- Edge (and WebView2): same rule, by 15 Mar 2027. Check every CA in the chain, including the root. CNSA 1.0 (RFC 9151).
- Windows: P-256 roots removed on 23 Feb 2027. Other products to follow.
Sources: [S4][S7]

### Mozilla: 3 Dec
- Firefox: X25519MLKEM768 first, then **P-384** ahead of X25519/P-256.
- Server operators: enable P-384 where hybrid is impossible (works with TLS 1.2 too). Automate the certificate lifecycle with ACME.
- Web PKI: interim measures against P-256 in coordination with CAs, **no date**.
Source: [S5]

### Google Trust Services, Let's Encrypt: 3–4 Dec
- GTS: ECDSA issuance paused. P-256 intermediates revoked within 90 days. Use RSA in the meantime. Don't pin intermediates. Check P-384/P-521 support.
- LE: not affected (P-384). ACME default P-384 / RSA-3072. Implement MTC support.
Sources: [S2][S3][S6]

### Anthropic and OpenAI: 5 Dec
- Their own migration in **H1 2027**, critical systems earlier.
- Methods restricted. Safeguards so that models don't help build attacks on common cryptography.
Sources: [S17][S18]

### CISA (agentic frameworks): 30 Nov
- Reduce exposure, patch quickly, phishing-resistant MFA, least privilege, central logs, watch for activity bursts.
Source: [P4]

## What has *not* changed

- RSA is not considered broken. RSA-3072/4096 is a recommended alternative.
- ML-KEM and ML-DSA remain the post-quantum foundation.
- There is no recommendation for end users to change passwords, passkeys or banking apps because of this news.
- Germany's BSI and the UK's NCSC: no new statement found (as of 8 Dec). Check before publishing.
