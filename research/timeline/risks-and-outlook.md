# Risks and outlook

Status: 8 December 2026. This file is **forward-looking**. Facts are marked with source keys from
[sources.md](sources.md); everything else is an assessment. Likelihood is given as *low / medium / high*
over the next 24 months and is a judgment, not a measurement.

---

## 1. Where we start

- A classical weakness in "some cryptography currently in use" is known to the US government and two AI labs.
  Most likely it is 256-bit elliptic curves (P-256), but that is not confirmed [S10][S17][S12][S14].
- The method is withheld and no public attack exists. Officially there is "no immediate and widespread threat" [S10].
- Separately, a quantum attack on structured lattices is public. It is galactic today, and improvements are expected [S21].
- Browsers have set hard dates: Windows 23 Feb, Chrome and Edge 15 Mar 2027 [S1][S4][S7].
- AI is speeding up vulnerability discovery and exploitation in general [P2][P4][P6][P10].

---

## 2. Risks and possible developments

### A. The cracks widen (cryptanalysis)

| # | Development | Likelihood | Why |
|---|---|---|---|
| A1 | **Global research focus on the hint.** Universities, government agencies (NSA, GCHQ, BSI, ANSSI, Chinese and Russian services) and AI labs work on reconstructing and extending the withheld method. | high | The NSA's exclusion list and "in the underlying mathematics" narrow the search a lot. Valsorda drew the P-256 conclusion within hours [S12]. |
| A2 | **Independent rediscovery** by other labs or open models. | medium–high | Frontier capability reaches competitors within months. The labs say they found it "separately", so two independent finds already exist [S17]. |
| A3 | **Better attacks.** "Attacks only get better": each published step makes the next one cheaper. | high | The CIRG expects improvements to the lattice attack [S21]. The same pattern holds for every past breakthrough (MD5, SHA-1, RSA factoring). |
| A4 | **Spillover to related problems:** Curve25519 (X25519, Ed25519), secp256k1 (Bitcoin, Ethereum), Brainpool, pairing-based schemes (BLS signatures, zk-SNARKs), possibly P-384. | medium (Curve25519) / low–medium (P-384) | Same family of hard problem. Mozilla already lists Curve25519 among the "weaker" algorithms [S5]. Larger curves probably buy time but not certainty. |
| A5 | **Erosion of confidence in "unbroken" assumptions** in general. The question shifts from "is it broken?" to "how long will it hold?". | high | Two AI-assisted results in one week, plus the HAWK/AES precedent [S20]. |
| A6 | **Lattice improvements** that move ML-KEM-512 or ML-DSA-44 into a critical range. | low (practical) / medium (margin lost) | The CIRG judges it still far away. Lower parameter levels would lose margin first [S21]. |
| A7 | **AI as a cryptanalysis multiplier** on both sides: automated proofs (Lean) speed up verification but also attack development. | high | Anthropic's papers come with machine-checked proofs [S22]. |

### B. Attackers go after what has become outdated

| # | Development | Likelihood | Why |
|---|---|---|---|
| B1 | **Targeted attacks on systems with outdated protection** (P-256 keys, non-hybrid key exchange, RSA-2048). This is the "n-day" principle applied to mathematics. | high once the method is known | The same pattern as known CVEs: exploitation concentrates on whatever is left unpatched [P6][P10]. |
| B2 | **More recording of traffic** (harvest now, decrypt later). States step up collection *now*, because decryption may come sooner. | high | Rational for state actors. The NSA says adversaries "are already collecting" [S14]. |
| B3 | **Forged certificates against clients that don't follow browsers** (apps, IoT, Java/.NET trust stores, older Android, middleboxes). | medium | The distrust only applies in Chrome, Edge and Windows. Many TLS clients have their own trust stores and update slowly. |
| B4 | **Forged signatures on firmware and software** (secure boot, OTA updates for cars and routers, code signing) if a P-256 signing key can be computed. This is a supply-chain attack with validly signed malware. | low–medium, very high impact | Signing keys are long-lived, valuable, and often fixed in hardware. |
| B5 | **Downgrade attacks**: forcing a fallback to weaker key exchange or older protocol versions where clients still accept them. | medium | History: FREAK, Logjam, POODLE. |
| B6 | **Agentic attack frameworks automate the hunt for stragglers**: scanning for P-256-only endpoints, VPNs without hybrid, and so on. | high | CISA: frameworks raise speed and scale, not tactics [P4]. |
| B7 | **Theft of crypto assets**, if secp256k1 is affected (addresses with exposed public keys). | low (not indicated so far) | No statement covers secp256k1. Conditional on A4. |
| B8 | **Espionage and leaks of the withheld findings** (attacks on labs, government agencies, contractors). | medium | The value of the knowledge is extremely high. Every secret has a half-life. |
| B9 | **Phishing and fraud around the migration**: fake "certificate update" emails, fake "quantum-safe" products, support scams. | high | Every big change has been followed by social engineering. 2026 breaches mostly start with phishing [P11]. |

### C. Risks from the migration itself

| # | Development | Likelihood | Why |
|---|---|---|---|
| C1 | **Outages from rushed certificate swaps** (broken pinning, old clients without P-384/RSA-3072, forgotten intermediates). A self-inflicted denial of service. | high | 27.5 % of new certificates are affected, with 100 days to fix it [S29]. GTS revokes *before* the Chrome deadline [S3]. |
| C2 | **Compatibility gaps**: embedded TLS stacks, old Android, appliances without P-384. They fall back to RSA, which NIST is also phasing out [S31]. | medium–high | Long device lifetimes. |
| C3 | **Revocation only partly works** (soft-fail CRL/OCSP, clients without revocation checks), so a compromised CA key is hard to contain outside browsers. | high | A known structural weakness of the Web PKI. |
| C4 | **Hardware-bound keys** (TPM endorsement keys, smartcards, HSMs, secure elements, eID chips, passports) can only be replaced by replacing the hardware. | high (as a delay) | Replacement cycles of 5–15 years. |
| C5 | **Vendor and supply-chain lag**: VPN gateways, firewalls, OT controllers, SaaS providers. | high | The organisation depends on others' roadmaps. |
| C6 | **Inventory gaps**: organisations don't know where P-256 is in use. | high | The NSA makes inventory step 1 [S11]. |
| C7 | **Double migration and fatigue**: P-256 → P-384 now, then → post-quantum later. Budget and staff are spent twice. | medium | Better: go straight to hybrid post-quantum where possible (X25519MLKEM768, MTC) [S1][S6]. |
| C8 | **False sense of security with P-384/RSA-3072**, if the attack scales. | low–medium | Unknown how the method scales. P-384 is an interim step, not a destination. |
| C9 | **Standards churn and divergent rules** (NIST's new timeline, CNSA 2.0, EU roadmap, BSI/ANSSI/NCSC) make compliance confusing. | high | NIST has announced a "more aggressive" timeline [S13]. Statements from Europe are still pending. |
| C10 | **Size and performance costs of post-quantum signatures** slow down authentication. Merkle Tree Certificates are needed but new. | medium | MTC general availability is only targeted for early 2027 [S6][S8]. |

### D. Society, governance, markets

| # | Development | Likelihood | Why |
|---|---|---|---|
| D1 | **Fight over disclosure norms**: secrecy (labs, NSA) vs. independent verification. Trust erodes and conspiracy narratives grow (old suspicions about the origin of the P-curve seeds). | high | Recht's criticism, the CIRG's call for openness, the reported NSA pause request [S24][S21][S19]. |
| D2 | **Asymmetry of knowledge**: whoever knows the method can use it before the public has migrated (vulnerability equities problem). | medium | Structurally present, not verifiable. |
| D3 | **Regulation**: tighter deadlines, reporting and inventory duties (NIS2, DORA, CNSA 2.0), liability and insurance exclusions for outdated cryptography. | high | Typical reaction after a public warning. EO 14412 [S9]. |
| D4 | **Limits on AI cryptanalysis**: research pauses, export controls on models, access tiers. This chills open research. | medium | Reported pause [S19]. Anthropic's Cyber Verification Program [P2]. |
| D5 | **Financial system and payments**: EMV, 3-D Secure, banking apps, interbank links. Regulators demand migration plans, and market nervousness follows each piece of news. | medium | Bank of England already names AI as a risk to cryptography (reported) [S24]. |
| D6 | **Digital identity**: EU ID wallet, eID cards and passports use P-256 in many places. Reissuance programmes are expensive and slow. | medium | [P14] (to be verified). |
| D7 | **Long-term confidentiality of archives** (health, law firms, diplomacy, R&D) encrypted with EC key exchange. These are leaks with a delay. | medium | Harvest now, decrypt later [B2]. |
| D8 | **Positive developments**: post-quantum adoption speeds up, crypto agility becomes the norm, shorter certificate lifetimes, MTC, AI-assisted defence (Glasswing), more diverse post-quantum families (HQC, SLH-DSA). | high | Cloudflare 2029 → 2027, labs H1 2027 [S8][S17]. Certificate lifetime 100 days from Mar 2027, 47 days from 2029 [H3]. |

---

## 3. The window of increased vulnerability: an estimate

### Method

Exposure is modelled as the product of two curves:

> **Exposure E(t) = U(t) × A(t)**
>
> - **U(t)** = share of systems in a segment that have **not yet migrated**. It falls as an S-curve
>   (logistic diffusion, as with patches and certificate swaps), with a long tail that never migrates.
> - **A(t)** = **availability of the attack** (0 = nobody, 1 = commoditised). It rises as an S-curve:
>   today only a few actors know it. After rediscovery or publication it spreads to the many.

The window of increased vulnerability is the period in which E(t) clearly exceeds the baseline
(threshold here 0.1). The peak comes where falling migration debt and rising attack availability cross.

### Assumptions for the curves

**A(t), attack availability.** Starts at about 0.1 (a few state actors) and reaches 50 % around mid-2027,
going from 10 % to 90 % in about 1.5 years. Reasons:
- Strong hints narrow the search (A1). A second independent find already exists (A2).
- Historically, an improved attack follows a public breakthrough within months. Weaponisation of known
  vulnerabilities takes a median of 80 days, and 88 % of public proof-of-concepts are exploited within 48 hours [P10].
- Uncertainty: if the method stays truly secret and very compute-intensive, the curve shifts right by
  1–3 years (scenario "contained"). If it leaks, it shifts left.

**U(t), migration debt per segment.** Calibrated against historical diffusion curves:

| Anchor | Observation | What it calibrates |
|---|---|---|
| Heartbleed (2014) | ≈ 600,000 vulnerable servers. About half patched after 1 month, then a plateau around 300,000 (still 309,000 after 75 days) [H1] | Fast first half, stubborn long tail |
| Symantec distrust (2017–2018) | 3.5 % of the top 1M sites still affected 3 months before Chrome 70. About 1 % before Chrome 66 [H2] | Hard browser deadlines push the web to ≈ 1–3 % |
| Certificate lifetime | Max 200 days since Mar 2026, 100 days from Mar 2027 [H3] | Every certificate rotates within ≤ 200 days anyway |
| Hybrid post-quantum key exchange | 73 % of browser connections to Cloudflare, 52 % of Firefox handshakes [S8][S5] | Browser/CDN side well ahead, servers and non-browser clients behind |
| Exploitation speed | Median 120 → 80 days from CVE to exploitation (2025 → H1 2026) [P10] | Pace on the attacker side |

### Result (model run, values rounded)

| Segment | Assumption: 50 % migrated | 10→90 % | Unmigrated Mar 2027 | End 2027 | End 2028 | Peak exposure | Window E > 0.1 |
|---|---|---|---|---|---|---|---|
| Browser-facing Web PKI (forced by Chrome/Edge) | early 2027 | 4 months | ≈ 8 % | ≈ 1 % | ≈ 1 % | **now** (Dec 2026–Mar 2027) | ≈ until Mar 2027 |
| Non-browser TLS clients and APIs | end 2027 | 2.5 years | ≈ 78 % | ≈ 48 % | ≈ 15 % | **end 2027** | until ≈ spring 2029 |
| Hybrid post-quantum key exchange on servers | mid 2027 | 2.5 years | ≈ 68 % | ≈ 35 % | ≈ 11 % | **autumn 2027** | until ≈ 2029 |
| Enterprise VPN, SSH, internal PKI | mid 2028 | 3.5 years | ≈ 86 % | ≈ 70 % | ≈ 41 % | **early 2028** | until ≈ end 2030 |
| Embedded, OT, hardware roots of trust | mid 2031 | 6 years | ≈ 96 % | ≈ 94 % | ≈ 88 % | **end 2028** | **into the late 2030s** |
| Already recorded traffic | cannot be migrated | – | 100 % | 100 % | 100 % | rises with A(t) | **permanent** |

Model script: [window_model.py](window_model.py) (`python3 window_model.py`). Change the parameters there and re-run.

### Reading

1. **Browser web: short window, now.** The risk is concentrated in the ≈ 100 days until 15 March
   2027, and only for targets a state actor would spend effort on (CA keys, high-value domains). After that
   this segment is largely closed, *provided* CAs and operators migrate on time.
2. **Peak of aggregate exposure: about mid-2027 to end of 2028 (12–24 months).** In this period the attack is
   likely spreading while a large share of non-browser clients, servers without hybrid, VPN/SSH and internal
   PKIs are still unmigrated. This is the main window of increased vulnerability.
3. **Long tail: 2029 to late 2030s.** Embedded systems, OT and hardware-bound keys stay vulnerable for a decade or more.
   They can only be protected by segmentation, compensating controls or replacement.
4. **Retroactive: permanent.** Traffic already recorded without hybrid protection is lost once the
   attack becomes practical. Migration does not protect it, it only limits future damage.

**Sensitivity:** If A(t) shifts one year to the right (method stays secret), the peak window
shrinks to roughly 2028–2029 and is noticeably smaller, because migration progresses in the meantime. If it shifts
half a year to the left (leak in early 2027), peak exposure rises by about a third and moves into 2027.
**Every quarter of faster migration reduces exposure more than any other lever.**

---

## 4. Scenarios (24 months)

| Scenario | Description | Subjective likelihood | Signposts |
|---|---|---|---|
| **Contained** | Weakness needs very high computation per key. Only states, only individual targets. Migration on time. | 35–45 % | Method stays secret, cost estimates in the "nation-state" range, no reports of forged certificates |
| **Creeping** | Method is rediscovered or leaks in 2027 and gets cheaper. Criminal use against the long tail. | 30–40 % | Papers on "improved ECDLP for prime curves", PoC tools, scans for P-256 endpoints, incident reports |
| **Cascade** | Generalises to Curve25519/secp256k1, plus lattice improvements. Only hybrids built on different mathematics hold. | 10–15 % | Statements on X25519/Ed25519, CIRG statement on EC, emergency guidance for messaging and crypto assets |
| **Overstated** | Weakness smaller than feared. Migration was still worthwhile, because post-quantum is coming anyway. | 10–15 % | Publication with modest cost reduction, no tightening of browser timelines |

The likelihoods are an assessment, for prioritisation, not a forecast.

## 5. Signposts to watch

- Publication or leak of the method. A CIRG statement on the classical advance.
- NIST's revised deprecation timeline. Statements from BSI, NCSC, ANSSI and ENISA. Apple's position.
- Statements on X25519/Ed25519 and secp256k1.
- Unusual certificate issuance in CT logs. Reports of forged signatures or firmware.
- Scanning activity for P-256-only endpoints (honeypots, GTIG/CISA reports).
- Migration metrics: share of P-256 CAs (ctlogs.dev), share of hybrid post-quantum connections (Cloudflare Radar).

## 6. What follows (cross-persona)

1. **Speed beats perfection:** the biggest lever is the migration curve U(t).
2. **Go hybrid post-quantum directly** where possible, instead of two migrations.
3. **Protect long-lived keys first** (CA, firmware signing, hardware roots of trust).
4. **Make the long tail visible:** inventory, segmentation and compensating controls for what cannot be replaced.
5. **Crypto agility as an architectural principle:** the next change will come faster.
6. **Don't neglect identity and patching:** the everyday risk (phishing, n-days) still dominates.

---

## Additional sources for this file

| Key | Source | Note |
|---|---|---|
| H1 | [CSO Online: Heartbleed patching effort stalls at around 300,000 vulnerable servers](https://www.csoonline.com/article/2365756/heartbleed-patching-effort-stalls-at-around-300000-vulnerable-servers.html) · [The Hacker News, May 2014](https://thehackernews.com/2014/05/300000-servers-still-vulnerable-to_9.html) | Errata Security scans: ≈ 600,000 → 318,239 after 1 month → 309,197 after ≈ 75 days. Port 443 only. |
| H2 | [Mozilla: Update on the distrust of Symantec TLS certificates](https://blog.mozilla.org/security/2018/07/30/update-on-the-distrust-of-symantec-tls-certificates/) · [Chromium: Symantec Legacy PKI](https://chromium.org/Home/chromium-security/symantec-legacy-pki) · [Scott Helme](https://scotthelme.co.uk/are-you-ready-for-the-symantec-distrust/) | 3.5 % of the top 1M (Jul 2018) before the final distrust. About 1 % before Chrome 66. Different measurement methods. |
| H3 | [DigiCert: TLS certificate validity FAQ](https://www.digicert.com/faq/tls-ssl-certificate-validity) · [Sectigo: 200-day validity](https://www.sectigo.com/blog/200-day-ssl-certificate-expiration-risk) | CA/B Forum Ballot SC-081v3 (Apr 2025): 200 days (Mar 2026), 100 days (Mar 2027), 47 days (Mar 2029). |
