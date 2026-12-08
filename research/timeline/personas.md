# What to do: by persona

Status: 8 December 2026. Each persona gets: **what it means for me**, **what to do now**, **what to
do by when**, **what not to do**. Urgency: 🟢 nothing urgent · 🟡 plan · 🔴 hard deadline.

Common basis (see [perspective.md](perspective.md)): The weakened cipher is real but has not been shown to be used.
The biggest everyday risks remain phishing, stolen logins and unpatched software.

---

## 1. Everyday user 🟢
*Browses, shops online and does online banking, on phone and desktop.*

**What it means for me:** Almost nothing changes for you right now. The browser and bank handle the hard
part. Websites that don't switch in time will show a full-page warning in Chrome and Edge from 15 March 2027.

**What to do now**
- Keep your browser, operating system and banking app **on automatic updates**. That is how the new
  cryptography reaches you.
- Use **passkeys** or an authenticator app instead of SMS codes where offered. Never type a code you receive into a
  page you reached through a link.
- From March 2027, **do not click through** a full-page certificate warning, especially for banking and shopping.

**What not to do:** Don't panic-change all your passwords. Don't install "quantum-safe" apps or VPNs from ads.

**One sentence:** "Update, use passkeys, and take warnings seriously."

## 2. Parents and grandparents (with tech-savvy children) 🟢
*Use a few apps and websites. Help comes from the family.*

**For the parents:** Same as the everyday user, reduced to three rules:
1. Say yes to updates.
2. If the browser shows a red warning page: stop and call your child.
3. No one from the bank, Microsoft or "the IT" calls to ask for codes. Hang up.

**For the helping children (checklist for the next visit)**
- Set automatic updates on all devices (phone, tablet, PC, router).
- Check whether old devices (e.g. Android < 10, Windows 10 without ESU, old iPads) still get updates, and replace them if not.
- Set up passkeys for email, bank and Apple/Google accounts, and keep recovery options current.
- Router: firmware up to date, default password changed.
- Agree a "family code word" against fake phone calls (AI voice cloning).

## 3. Corporate user (employee) 🟢
*Laptop, email, SaaS tools, VPN.*

**What it means for me:** IT is responsible. You may see more update prompts, new certificates
or re-logins in early 2027.

**What to do now**
- Install updates promptly and don't postpone restarts for weeks.
- Enrol phishing-resistant MFA (security key or passkey) when IT offers it.
- Report certificate warnings on internal sites to IT. Don't click through.
- Be especially suspicious of calls and chats asking you to "verify" (MFA fatigue, voice phishing).
  This is how most 2026 breaches started.

## 4. Corporate IT admin / sysadmin 🟡→🔴
*Clients, servers, internal PKI, VPN, Active Directory / Entra.*

**What it means for me:** Internal P-256 CAs and roots affect Windows from **23 Feb 2027**, if they are
in the Microsoft Trusted Root Program; internal enterprise roots per your own policy. Edge/WebView2 apps
from **15 Mar 2027**. In addition there is the NSA inventory mandate and agentic attackers who exploit known holes faster.

**Now (December)**
- **Crypto inventory:** Which CAs, VPN gateways, appliances, code signing and SSH keys use P-256, X25519/Ed25519
  or RSA-2048? Start with what has external dependencies.
- Internal PKI: plan a **P-384 or RSA-3072/4096** hierarchy and do not issue new P-256 CAs.
- Check whether TLS endpoints (proxies, load balancers, VPN) support **X25519MLKEM768** and **P-384**.
- Patch and MFA per the CISA agentic alert: reduce exposure, phishing-resistant MFA, least privilege, central logs.

**By Feb/Mar 2027**
- Re-issue all certificates in chains with P-256 CA keys. Test Windows clients with the new root store.
- Check WebView2 line-of-business apps.
- Remove certificate pinning on intermediates.

**2027**
- Crypto agility: certificate automation (ACME, internal too) so the next change takes days, not months.
- Ask vendors for PQ roadmaps (VPN, HSM, firmware signing).

## 5. Website / SaaS operator 🔴
*Public web servers, APIs, CDN, certificates.*

**What it means for me:** If your certificate chain contains a P-256 CA key, Chrome and Edge show a
full-page warning from **15 Mar 2027**. About **27.5 %** of new certificates in November were affected
(GTS WE1, ZeroSSL ECC, Cloudflare/SSL.com ECC, Sectigo E36, Amazon ECDSA 256 …). Let's Encrypt is **not** affected.

**Now**
1. **Check the chain:** For each domain, save the chain with `openssl s_client -connect host:443 -showcerts`
   and inspect every **CA** certificate with `openssl x509 -noout -text`. "NIST CURVE: P-256" or
   "prime256v1" means it is affected. Or look up your issuer in the CT/CSV lists from ctlogs.dev.
2. **GTS customers:** ECDSA issuance is paused. Switch to RSA or new P-384 intermediates now. The P-256 intermediates
   will be revoked around **early March 2027**, *before* 15 March.
3. **Amazon (ACM) customers:** 3.36 M certificates from P-256 CAs run past 15 Mar. Plan renewal early.
4. **Server key:** new keys as **P-384** or **RSA-3072**. Certbot: `--key-type ecdsa --elliptic-curve secp384r1`.
5. **Key exchange:** enable **X25519MLKEM768**, and put P-384 ahead of X25519/P-256 as the fallback.
6. Check clients of your API (SDKs, IoT, old Java/Android) for P-384/RSA-3072 support.

**Q1 2027:** Track Merkle Tree Certificates (LE, GTS, Cloudflare) and plan a test.

**Do not:** pin intermediates, or hard-code anything to P-256.

## 6. Executive / board (CEO, CFO, CISO-facing) 🟡
*Budget, risk, compliance, reputation.*

**What it means for us:** No acute incident, but **three hard dates** (23 Feb, ~3 Mar, 15 Mar 2027).
Missing them means warning pages for customers, which affects revenue and reputation. The long-term risk is that recorded data could
be decrypted later. Regulators and auditors will ask about a PQ plan (NIST timeline, CNSA 2.0, likely DORA/NIS2).

**Decisions now**
- **Mandate** a crypto inventory and P-256 switch by **end of January 2027**, with an owner and weekly status.
- **Budget** for PQ migration in 2027, not 2030 (benchmarks: AI labs H1 2027, Cloudflare end of 2027).
- Ask vendors and cloud providers for written PQ and P-256 timelines (supply chain).
- Classify data with long confidentiality needs (health, IP, M&A, personal data). It needs PQ protection first.
- Put the topic in perspective: most breaches start with phishing and credentials, so the identity budget
  must not be cut in favour of crypto.

**Three questions for the CISO:** (1) Where is P-256 in our chains? (2) Is X25519MLKEM768 active on our
external endpoints? (3) How long would it take us to swap a cipher everywhere?

## 7. Developer / app vendor 🟡
*Writes software that uses TLS, signatures or tokens.*

- Don't hard-code algorithms. Make them configurable (crypto agility).
- Update TLS libraries (OpenSSL 3.5+, BoringSSL, Go 1.24+, rustls) for X25519MLKEM768.
- JWT/JOSE: prefer ES384 or RS256 with RSA-3072+ over ES256. Treat EdDSA (Ed25519) as uncertain until clarified. Plan PQ JWTs (Cloudflare targets Q2 2027).
- Mobile apps with certificate pinning: switch to SPKI pinning on your own keys, or remove pinning. Otherwise
  the app breaks when the CA changes.
- Firmware/updates: signing keys are long-lived and valuable. Check P-384, RSA-3072 or hybrid ML-DSA.

## 8. Cryptography researcher 🟡
*Academia, standards, cryptanalysis.*

**Situation:** Two AI-assisted results in one week. One is public and formalised (lattice, Lean), the other
withheld (classical, probably EC). The CIRG expects improvements to the lattice attack. Disclosure norms are contested
(Recht vs. labs, NSA asks for a pause).

**Priorities**
- Review the lattice papers and the Lean formalisation (does each statement say what the paper says?), and push on attack costs.
  The CIRG explicitly asks for this.
- Work on ECDLP: reconstruct independently what the hints suggest (structure of 256-bit curves, NSA exclusion list). It is the only way
  to an independent assessment.
- Standardisation: diverse schemes (code-based HQC, hash-based SLH-DSA, isogenies?), hybrid constructions,
  higher parameter levels.
- Help shape disclosure norms: what should AI labs publish, and when? The CIRG as a model?
- Use AI tools yourself, with a verifiable outcome (proofs, formalisation), as Anthropic did.

## 9. Security researcher / infrastructure defender 🟡
*SOC, threat intel, red team, critical infrastructure (OT/ICS).*

**Situation:** Agentic frameworks (ARTEX, Cairn, PentAGI, HexStrike, Cyber Strike AI) speed up known
attack chains. CVE volume has doubled. The median time to exploitation is 80 days, often less than 48 hours with a public PoC.
Crypto changes cause outages that attackers can exploit (confusion, "certificate warning" phishing).

**Priorities**
- **Detection:** activity bursts, disabled security tools, unusually high request rates (CISA indicators).
  Agentic attacks are faster but not different.
- **Prioritisation:** KEV and exploitation signals instead of the CVSS flood (1 in 431 CVEs is exploited).
- **OT/ICS:** devices with fixed P-256/RSA-2048 keys and no update path → inventory, segmentation, vendor pressure.
  These are where long-lived keys sit.
- **Phishing intel:** expect campaigns around "certificate change" and "quantum security".
- **Red team:** test with agentic tools yourself, with authorisation, to see what the attacker sees.
- Harvest-now-decrypt-later: identify traffic flows (VPN, backups, inter-DC links) that run without hybrid PQ.

## 10. Other personas (suggestions)
- **Crypto / Bitcoin holder:** secp256k1 is not P-256, and no statement covers it. Watch it, don't sell in panic, and don't reuse
  addresses (public key exposed).
- **Journalist / communicator:** separate the two stories (lattice ≠ P-256). "Broken" in the cryptographic
  sense ≠ "anyone can decrypt".
- **Small business owner without IT:** ask your hosting provider and website agency: "Is our certificate affected by the
  Chrome March 2027 change?" Turn on automatic updates and MFA.
- **Public sector / regulated industries:** CNSA 2.0 (US), check the forthcoming BSI/NCSC/ENISA statements, NIS2/DORA documentation.
