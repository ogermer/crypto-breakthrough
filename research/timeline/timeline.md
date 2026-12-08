# Timeline

Status: 8 December 2026. Levels: ✅ verified in the primary source · 📰 reported by credible
secondary sources · ⚠️ single source or unverified. Source keys like `[S12]` point to [sources.md](sources.md).

Thread markers: **L** = lattice result (quantum, structured lattices) · **E** = undisclosed classical
advance (most likely 256-bit elliptic curves) · **P** = policy and ecosystem response.

---

## Background (2024 – October 2026)

| Date | Thread | Event | Level |
|---|---|---|---|
| 13 Aug 2024 | P | NIST publishes FIPS 203 (ML-KEM), 204 (ML-DSA) and 205 (SLH-DSA). Browsers and CDNs ship ML-KEM as a hybrid with X25519. | ✅ [S30] |
| Oct 2024 | P | Firefox enables post-quantum TLS key exchange. By Dec 2026, 52% of Firefox TLS handshakes use it. | ✅ [S5] |
| Jun 2026 | P | US Executive Order 14412 on upgrading digital infrastructure. The Dec 2 joint statement refers back to it. | 📰 [S9][S10] |
| 28 Jul 2026 | L | Anthropic, "Discovering cryptographic weaknesses with Claude": key recovery against the signature *candidate* HAWK-256 drops from 2^64 to 2^38, and a 7-round AES-128 attack runs 200–800× faster than the previous best. No practical impact, Anthropic says. | ✅ [S20] |
| 20 Oct 2026 | P | Compromise of eMudhra intermediate certificates. Mozilla protects Firefox users within 3 hours. Not related, but it shows how fast browsers can act. | 📰 [S5] |
| 27 Oct 2026 | P | NIST IR 8547 final: quantum-vulnerable algorithms (RSA, ECDSA, ECDH) deprecated after 2030, disallowed after 2035. | 📰 [S31] |
| Oct 2026 | E | Aaronson writes that labs have begun testing models against cryptographic protocols. | ⚠️ [S24] |

## November 2026: the lattice result

| Date | Thread | Event | Level |
|---|---|---|---|
| Nov 2026 | P | Firefox lands post-quantum *authentication*, for private PKI only. There are no publicly trusted PQ CAs yet. | ✅ [S5] |
| 16 Nov | L | Anthropic shares "a collection of mathematical results" with several cryptographers who later form the CIRG statement. | ✅ [S21] |
| 16–17 Nov | L | Invitation-only lattice workshop at MIT. Reports link it to the result. | ⚠️ [S25] |
| 25 Nov | L/E | Scott Aaronson writes he is "virtually certain" labs hold unpublished results. | 📰 [S24] |
| Late Nov | L | A SHA-3 hash of a paper title is published as a commitment, and someone guesses the title. It points at lattices. (The hash function and who posted it are not confirmed.) | ⚠️ [S24] |
| 28 Nov | L/E | The Guardian: experts believe AI labs sit on "bombshell" revelations. | 📰 [S27] |
| 29 Nov | L | The CIRG website appears and is shared by an Anthropic engineer. An RSA-2048 rumour circulates on X and is not borne out. | 📰 [S24] |
| 30 Nov | L | Reuters and the Guardian report Anthropic's planned announcement. | 📰 [S26][S27] |
| 30 Nov | L | Anthropic publishes **four papers and a Lean 4 formalisation** (132 main statements, kernel-checked). Lead paper: "Galactic quasi-polynomial quantum algorithms for integral and module lattices". The README says the algorithms are not practical for ML-KEM and ML-DSA parameters. | ✅ [S22] |
| 30 Nov | L | **CIRG "Initial Assessment"**: the attack is real but asymptotic, with no classical improvement. Even ~2^1000 quantum operations would be far below its cost for ML-KEM-512 and ML-DSA-44. It "falls far short of compromising the current NIST standards". Improvements are expected. Five recommendations (see [recommendations.md](recommendations.md)). | ✅ [S21] |
| 1 Dec | L | Ben Recht criticises the embargo as a "scare campaign". The debate over disclosure norms begins. | 📰 [S24] |

## December 2026: the classical advance and the response

| Date | Thread | Event | Level |
|---|---|---|---|
| 1–2 Dec | E/P | **NSA advisory "Immediate Actions Push Toward PQC"**: inventory algorithms and flag anything not in CNSA 1.0/2.0, *e.g. elliptic curves other than P-384 or P-521, EdDSA*. Use hybrid key exchange per RFC 10024. RSA-3072 or P-384 for roots. P-256 is not named, only excluded. | 📰 [S11][S12] (PDF blocked) |
| 2 Dec | E/P | **NSA press release**: national security systems should "immediately accelerate" the PQC transition. Reason: frontier AI companies "responsibly disclose[d] recent discoveries". | 📰 [S9][S11] |
| 2 Dec | E/P | **Joint statement ONCD, NSA, CISA**: discoveries "impact the security of some cryptography currently in use". They "do not present an immediate and widespread threat". Industry should "expeditiously upgrade". | ✅ [S10] |
| 2 Dec | E | Filippo Valsorda reads the advisory as: 256-bit curves (P-256 and Curve25519/X25519/Ed25519) "likely broken or significantly weaker". ML-KEM/ML-DSA "doing fine". Deploy X25519MLKEM768 now. | ✅ [S12] |
| 3 Dec | P | **NIST statement**: confident in its PQC standards after assessing Anthropic's results. Organisations should "aggressively accelerate" PQC. A revised, **more aggressive deprecation timeline** is coming, with no date given. | ✅ [S13] |
| 3 Dec | P | **Chrome**: from **15 Mar 2027**, Chrome stops trusting CA keys using ECDSA P-256, with a full-page interstitial. Replace with a CA that is "ideally" CNSA 1.0 compliant. Move server keys off P-256 and enable X25519MLKEM768. Merkle Tree Certificates "very early next year". | ✅ [S1] |
| 3 Dec | P | **Mozilla**: "substantial advance in classical cryptanalysis of at least one widely deployed public-key cryptosystem"; an "immediate but narrow threat". Firefox keeps preferring X25519MLKEM768 and moves P-384 ahead of X25519 and P-256. It is evaluating interim Web PKI mitigations, with **no deadline**. Some Firefox components still use P-256, Curve25519 and RSA-2048. | ✅ [S5] |
| 3 Dec | P | **Google Trust Services** temporarily stops ECDSA issuance until P-384+ intermediates exist, and revokes all P-256 intermediates "within the next 90 days" (≈ early March 2027). RSA is unchanged for now. | ✅ [S3] |
| 3 Dec | P | **Let's Encrypt**: its ECDSA roots and intermediates are already P-384 (not affected). It recommends ACME clients default to P-384 and RSA-3072, and targets MTC general availability for early Feb 2027. | ✅ [S6] |
| 3 Dec | P | **Cloudflare "Project Quantum Leap"**: full post-quantum target moved from 2029 to **end of 2027**. 73% of browser connections to Cloudflare are already PQ-encrypted. | ✅ [S8] |
| 3 Dec | E | **Bruce Schneier**: the advisory "implies a break to elliptic curve systems". Later edit: a "reliable source" says "ECC P-256 was broken", and he does not know the details. | ✅ [S14] |
| 3 Dec | E | NYT: the NSA asked OpenAI and Anthropic to pause cryptography research. | ⚠️ [S24] |
| 4 Dec | P | **Microsoft**: Edge stops trusting P-256 CA keys by **15 Mar 2027** (WebView2 apps too). The Trusted Root Program removes P-256 roots for **Windows on 23 Feb 2027**. Other products are being evaluated. | ✅ [S4][S7] |
| 4 Dec | P | GTS page on P-256 intermediate revocation: "replace them as soon as possible". Chrome confirms its CT log policy is unchanged. | ✅ [S2] / 📰 [S15] |
| 4 Dec | E | Industry reactions. Rob Joyce: "no break of RSA", ECC "still solid". Chris Krebs and NCC Group: nothing is broken in practice. Dave Kennedy: "something materially here". | 📰 [S16] |
| 5 Dec | E | **Joint statement, Anthropic and OpenAI**: their researchers *separately* found weaknesses "in the underlying mathematics", while testing unreleased models. They are not a threat to NIST PQC and not an immediate public threat. They were reported to the US government and are **unrelated to the lattice papers**. Methods are restricted, and both companies move their own migration to **H1 2027**. No algorithm named. | ✅ [S17][S18] |
| 7 Dec | E | SecurityWeek, citing Reuters: Google, OpenAI and Anthropic suspended AI cryptography research at the NSA's request. | ⚠️ [S19] |
| 8 Dec | P | ChatGPT summary: "P-256 migration becomes a concrete operational requirement". | see [chatgpt-share.md](chatgpt-share.md) |

## Coming up

| Date | Thread | What is due | Level |
|---|---|---|---|
| 10 Dec 2026 | P | US House Homeland Security subcommittee hearing on AI and encryption. | ⚠️ [S24] |
| "Soon" | P | NIST revised deprecation timeline replacing IR 8547's 2030/2035. | ✅ [S13] |
| "Coming weeks" | P | Mozilla PQ roadmap and Web PKI plan, coordinated with CAs. | ✅ [S5] |
| 1 Jan 2027 | P | CNSA 2.0 required for new US national-security acquisitions. | 📰 [S28] |
| Jan 2027 | P | GTS Merkle Tree Certificate test endpoint. Chrome MTC availability "very early next year". | ✅ [S1][S3] |
| Early Feb 2027 | P | Let's Encrypt MTC general availability (target, not firm). | ✅ [S6] |
| 23 Feb 2027 | P | **Windows** removes trust in ECDSA P-256 roots. | ✅ [S7] |
| ≈ 3 Mar 2027 | P | GTS P-256 intermediates revoked (90 days after 3 Dec). | ✅ [S3] (date computed) |
| **15 Mar 2027** | P | **Chrome and Edge distrust P-256 CA keys** (Chrome 164+). About 27.5% of November's new certificates chained through 64 P-256 issuing CAs. | ✅ [S1][S4] / 📰 [S29] |
| H1 2027 | P | Anthropic and OpenAI finish migrating their own systems. | ✅ [S17] |
| Q1–Q2 2027 | P | Cloudflare: PQ MTC issuance (Q1), PQ TLS/SSH/JWT interfaces (Q2). | ✅ [S8] |
| End 2027 | P | Cloudflare fully post-quantum. | ✅ [S8] |
| 2030 / 2035 | P | IR 8547 deprecate / disallow dates. Expected to be pulled forward. | 📰 [S31] |
| 31 Dec 2031 | P | CNSA 2.0 algorithms mandatory for US national security systems. | 📰 [S28] |

## Open questions

- Which algorithm, and how weak? Is the cost reduction enough to break P-256 keys for a state actor, and at what cost per key?
- Is Curve25519 (X25519, Ed25519) affected? That matters for Signal, WhatsApp, SSH, WireGuard and Bitcoin/Ethereum (secp256k1).
- Will the CIRG review the classical advance as it did the lattice result?
- Will Apple and Mozilla set hard dates? No Apple statement was found.
- When will the methods be disclosed, and will independent cryptographers be able to verify them?
