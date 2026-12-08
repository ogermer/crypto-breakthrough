# Sources, with notes

Status: 8 December 2026. **Read** = page fetched and read for this research. **Via** = known only through
quotes in other sources (primary blocked or not fetched). Notes say what each source is good for and
where to be careful.

## A. Primary sources: browsers, CAs, infrastructure

| Key | Source | Date | Status | Note |
|---|---|---|---|---|
| S1 | [Google: Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 3 Dec 2026 | Read | **The** primary source for the 15 Mar 2027 deadline. Says "CA keys", "ideally CNSA 1.0", MTC "very early next year". Gives no reason beyond "increased urgency" and no Chrome version. |
| S2 | [GTS: ECDSA P-256 Intermediate CA Revocation](https://developers.google.com/public-key-infrastructure/updates/december2026-ecdsa-intermediate-revocation) | 4 Dec 2026 | Read | GTS revokes its own P-256 intermediates, "replace as soon as possible". No exact date. |
| S3 | [GTS: Issuing CA Defaults and Cryptographic Updates](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults) | 3 Dec 2026 | Read | ECDSA issuance paused. Revocation "within the next 90 days" (≈ 3 Mar 2027). RSA unchanged. MTC test in Jan 2027. Important for GTS customers: revocation comes *before* Chrome's deadline. |
| S4 | [Microsoft Edge: Post-quantum certificate changes](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/) | 4 Dec 2026 | Read | Edge and WebView2 follow Chrome (15 Mar 2027). Cites CNSA 1.0 = RFC 9151 and RFC 10024 for hybrid. |
| S5 | [Mozilla: Accelerating our post-quantum transition](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) | 3 Dec 2026 | Read | Best wording on the threat ("immediate but narrow"). Key-share order. Admits Firefox components use P-256/Curve25519/RSA-2048. **No deadline.** The Register simplifies the key-share order. |
| S6 | [Let's Encrypt: crypto algorithms](https://letsencrypt.org/2026/12/03/crypto-algorithms.html) | 3 Dec 2026 | Read | LE is not affected (P-384 intermediates). ACME defaults P-384/RSA-3072. MTC GA target early Feb 2027 (not firm). |
| S7 | [Microsoft Trusted Root Program: Announcements](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md) | 4 Dec 2026 | Read | Only source for **Windows 23 Feb 2027**. Says "root certificates" (narrower than Edge). |
| S8 | [Cloudflare: Project Quantum Leap](https://blog.cloudflare.com/project-quantum-leap/) | 3 Dec 2026 | Read | Full PQ by end of 2027 (was 2029). 73 % of browser connections already PQ. Free PQ certificates. Good for "how fast can a big player move". |
| S15 | [Chrome ct-policy: CT requirements unchanged](https://groups.google.com/a/chromium.org/g/ct-policy/c/yX-_vJ-ha8U) | 4 Dec 2026 | Via ctlogs | CT logs still use P-256, and that stays for now. |
| S29 | [ctlogs.dev: Chrome will stop trusting P-256 CAs](https://ctlogs.dev/blog/post-quantum-tls-certificates) | 3–7 Dec 2026 | Read | **Best data source:** 64 P-256 CAs, 27.5 % of November certificates, CSV of the CAs, 3.36 M certificates past the deadline (98.5 % Amazon). The latter part of the page was only read as a summary. |

## B. Primary sources: governments and standards bodies

| Key | Source | Date | Status | Note |
|---|---|---|---|---|
| S10 | [CISA/NSA/ONCD joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) | 2 Dec 2026 | Read | Official wording "do not present an immediate and widespread threat". No algorithms named. Also on whitehouse.gov as a PDF (not extractable). |
| S11 | [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) + advisory "Immediate Actions Push Toward PQC" (media.defense.gov PDF) | 1–2 Dec 2026 | Via (HTTP 403) | Content known only through Schneier, Valsorda and Gizmodo quotes. The **exclusion list** (curves other than P-384/P-521, EdDSA) is the basis of the P-256 inference. |
| S13 | [NIST statement on recent research](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) | 3 Dec 2026 | Read | Confidence in PQC, "aggressively accelerate", **new deprecation timeline soon**. Does not mention P-256. |
| S28 | [CNSA (Wikipedia)](https://en.wikipedia.org/wiki/Commercial_National_Security_Algorithm_Suite); NSA CNSA 2.0 FAQ via Strobes | – | Background | CNSA 1.0 = P-384, RSA-3072+. CNSA 2.0 dates (1 Jan 2027 acquisitions, 31 Dec 2031 mandatory). |
| S30 | [FIPS 203 ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) (also 204, 205) | 13 Aug 2024 | Background | The standards the lattice debate is about. |
| S31 | [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) | 27 Oct 2026 (final) | Via | 2030/2035 dates. Will be superseded by the timeline NIST announced. |

## C. Primary sources: AI labs and researchers

| Key | Source | Date | Status | Note |
|---|---|---|---|---|
| S17 | [Anthropic: Joint statement on cryptography](https://www.anthropic.com/news/joint-statement-cryptography) | 5 Dec 2026 | Read | Key text: "unrelated to Anthropic's recent papers on lattice cryptography". H1 2027 migration. **No algorithm named.** |
| S18 | [OpenAI: Joint statement](https://openai.com/index/joint-statement-recent-advances-cryptography/) | 5 Dec 2026 | Read | Identical to S17. OpenAI also lists an 8-company PQ statement dated 2 Dec (not read). |
| S20 | [Anthropic: Discovering cryptographic weaknesses with Claude](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) | 28 Jul 2026 | Read | Precursor: HAWK 2^64→2^38, AES-7 200–800×. Shows the capability curve. |
| S21 | [CIRG: Initial Assessment](https://cirg.org/statements/1/) · [cirg.org](https://cirg.org/) | 30 Nov 2026 | Read | **The** independent assessment of the lattice result. 21 members (Boneh, Green, Heninger, Peikert, Micciancio …). **Aaronson is not a member.** Cost figure "2^1000" (rendered as "21000" in the HTML text). |
| S22 | [GitHub anthropics/formal-math/lattices](https://github.com/anthropics/formal-math/tree/main/lattices) | 30 Nov 2026 | Read | Four papers, 132 main statements in Lean, checked by two kernels. "Not practical for ML-KEM/ML-DSA parameters." |
| S12 | [Filippo Valsorda: What to make of the NSA advisory](https://words.filippo.io/nsa-advisory/) | 2 Dec 2026 | Read | Most influential expert reading (256-bit curves "likely broken or significantly weaker"). An **interpretation**, not knowledge. |
| S14 | [Schneier: NSA urging rapid transition to PQC](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) | 3 Dec 2026 | Read | "Reliable source": P-256 broken. Undated edit, no details. Often quoted, rarely with his caveat. |

## D. Press and analysis

| Key | Source | Date | Status | Note |
|---|---|---|---|---|
| S9 | [Gizmodo: NSA issues vague warning](https://gizmodo.com/nsa-urges-immediate-encryption-upgrades-following-discoveries-by-ai-companies-2000848325) | 2 Dec 2026 | Read | Good summary of the NSA documents. Its algorithm list is incomplete. |
| S16 | [SecurityWeek: Feedback Friday](https://www.securityweek.com/industry-reactions-to-ai-driven-encryption-warnings-feedback-friday/) | 4 Dec 2026 | Read | Counter-voices: Rob Joyce, Chris Krebs, NCC Group. Useful for balance. |
| S19 | [SecurityWeek: OpenAI, Anthropic confirm flaws](https://www.securityweek.com/openai-anthropic-confirm-cryptographic-flaws-as-browsers-move-away-from-p-256/) | 7 Dec 2026 | Read | Contains the Reuters claim of a research pause (Google too). **Unverified.** |
| S23 | [The Register: Google, Mozilla kicking out P-256](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707) | 4 Dec 2026 | Read | Readable overview. Simplifies Mozilla's key-share order. |
| S24 | [postquantum.com: Is P-256 broken?](https://postquantum.com/post-quantum/is-p256-broken/) · [Anthropic lattice attack](https://postquantum.com/post-quantum/anthropic-lattice-attack-ml-kem/) | 1–6 Dec 2026 | Read | Most detailed chronology (Guardian, Musk, NYT, Aaronson, hearing on 10 Dec). Single author, works with **unnamed sources**. Mark everything from here as ⚠️. |
| S25 | [William OGOU: Did AI break encryption?](https://blog.ogwilliam.com/post/anthropic-ai-lattice-cryptanalysis-cirg-pqc-guide) | 1 Dec 2026 | Read | Only source for the MIT workshop (16–17 Nov) and CIRG overlap. Low reliability. |
| S26 | [Reuters: Anthropic plans announcement](https://www.reuters.com/technology/anthropic-plans-announcement-around-security-post-quantum-encryption-sources-say-2026-11-30/) | 30 Nov 2026 | From repo links.html | Not re-checked. |
| S27 | Guardian [28 Nov](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos) · [30 Nov](https://www.theguardian.com/technology/2026/nov/30/anthropic-to-announce-it-has-cracked-encryption-designed-to-protect-against-quantum-computers) · [Explainer](https://www.theguardian.com/technology/2026/nov/30/anthropic-encryption-algorithm-data-security-post-quantum-cryptography-claude-explainer) | 28–30 Nov 2026 | From repo links.html | The 30 Nov headline ("cracked") overstated the result. |
| – | [BleepingComputer](https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/) · [The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html) | 4–5 Dec 2026 | Read | THN dates the Chrome announcement to 4 Dec (wrong; it was 3 Dec). Sulat survey: 8 of 39 large sites affected. |
| – | [Xenospectrum](https://xenospectrum.com/en/chrome-firefox-p256-https/) · [Browserfy](https://browserfy.net/index.php/2026/12/08/chrome-edge-p256-certificates-march-2027/) | 4–8 Dec 2026 | Read | Chrome 164 / 00:00 UTC (via a CCADB post, not read). ≈ 330 sub-CAs and 3 roots with P-256. Several unverified details. |
| – | [ppc.land: EU ID wallets rely on P-256](https://ppc.land/eu-id-wallets-rely-on-p-256-a-curve-chrome-drops-for-cas-on-march-15/) | Dec 2026 | Search result only | Pointer to the broader P-256 dependency (eIDAS wallets). Check before using. |
| – | gHacks, Quartz, Decrypt, Crypto Briefing | Dec 2026 | Not readable (403) / not read | Do not cite. |

## E. Perspective: agentic attacks, CVEs, breaches

| Key | Source | Date | Status | Note |
|---|---|---|---|---|
| P1 | [Anthropic: Disrupting the first reported AI-orchestrated cyber espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage) | 13 Nov 2025 | Read | GTG-1002: 80–90 % autonomous, ≈ 30 targets. The reference case for "agentic attack". |
| P2 | [Anthropic: Project Glasswing](https://www.anthropic.com/glasswing) | 7 Apr 2026 (updated Oct) | Read | Partner list, "thousands of zero-days", Cyber Verification Program (6 Oct). |
| P3 | [Anthropic: Claude Mythos Preview](https://www.anthropic.com/research/mythos-preview) | 7 Apr 2026 | Read | Technical details, examples (OpenBSD, FFmpeg, FreeBSD CVE-2026-4747), CyberGym 83.1 %. |
| P4 | [CISA: Defending Against Malicious Use of Agentic Offensive Frameworks](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks) | 30 Nov 2026 | Read | Official. Names ARTEX, Cairn, PentAGI, HexStrike, Cyber Strike AI. "Same TTPs, more speed and scale". **Contains no victim counts.** |
| P5 | [UV Cyber: Agentic AI threats increasing](https://www.uvcyber.com/resources/threat-advisories/special-report-agentic-ai-threats-increasing) | 2 Dec 2026 | Read | Numbers (200+ organisations in 11 days, 600+ FortiGates). **Not from CISA**, unverified. |
| P6 | [Google GTIG: Vulnerability discovery and exploitation trends in the AI era](https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era) | 30 Sep 2026 | Read | **Best data source for exploitation:** 18 vs 10.5/month, 1 in 431 exploited, BeyondTrust 4 days. Unread follow-ups: "ARTEX and Friends", "Agentic Threat Activity Crosses a Significant Threshold". |
| P7 | [Brandefense: CVE statistics 2026](https://brandefense.io/blog/cve-statistics-2026-why-vulnerability-volume-is-surging/) | 26 Oct / 10 Nov 2026 | Read | Monthly NVD figures for 2026, KEV per 1,000 CVEs. Doesn't estimate an AI share (correctly). |
| P8 | [IntruForce: 2026 has more CVEs than 2024 and 2025 combined](https://intruforce.com/resources/cve-2026-preliminary-results) | 24 Nov / 2 Dec 2026 | Read | Compares counters (NVD vs cve.tools). Mozilla/Mythos figure (271 of 423). |
| P9 | Google GTIG on an AI-developed zero-day | 11 May 2026 | Via P7 | 2FA bypass. Primary not read. |
| P10 | [The Register: This year's bug count just passed 100K](https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882) | 13 Nov 2026 | Read | 100,222 (VulnCheck). Median time to exploitation 120 → 80 days. CrowdStrike 88 % < 48 h. |
| P11 | [SpyCloud: Running list of 2026's biggest data breaches](https://spycloud.com/blog/data-breaches-2026/) | Sep 2026+ | Read | Good on ShinyHunters, FortiBleed, BlueKit (sessions/passkeys). Separates claimed vs published. |
| P12 | [Stingrai: Biggest data breaches of 2026](https://www.stingrai.io/blog/biggest-data-breaches-2026) | 13 Nov 2026 | Partly read | Ranked by official figures, strong on Japan (Arara, Ymirlink, KDDI). Second half only read as a summary. |
| P13 | [KELA: 2026 AI Threat Landscape Report](https://kelacyber.com/resources/research/2026-mid-year-ai-threat-landscape) | 2026 | Landing page only | Report is gated. 49,700+ AI session cookies, self-hosted LLMs. |
| P14 | ppc.land (see D) | – | – | P-256 in EU ID wallets. |

## Not yet checked, worth doing

- NSA advisory PDF directly (blocked by 403 from here; try in a browser).
- CCADB post on Chrome 164 / 00:00 UTC: <https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o>
- Mozilla dev-security-policy thread on P-256 CAs: <https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/DrqJottQ5sU>
- GTIG "ARTEX and Friends" and "Agentic Threat Activity Crosses a Significant Threshold".
- Statements from BSI, NCSC, ENISA and ANSSI after 2 Dec (none found).
- Apple (Safari/iOS trust store): no statement found.
- House Homeland Security hearing on 10 Dec 2026.
