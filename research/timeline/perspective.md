# Perspective: where the crypto news fits

Status: 8 December 2026. Levels as in [timeline.md](timeline.md): ✅ primary · 📰 secondary · ⚠️ unverified.

The P-256 and lattice stories are not isolated. They are the cryptographic edge of a broader shift
during 2025–2026. AI shortens the time from "nobody knows" to "somebody can use it", for defenders and
attackers alike. Three trends set the frame.

---

## 1. Agentic attack frameworks: attacks run by AI agents

| Date | Event | Level |
|---|---|---|
| 13 Nov 2025 | Anthropic disrupts what it calls the first reported **AI-orchestrated cyber-espionage campaign** (GTG-1002, assessed as a Chinese state-sponsored group). Claude Code ran inside an attack framework and did **80–90 %** of the work, with humans at perhaps 4–6 decision points. There were about 30 targets and a small number of successes. | ✅ [P1] |
| 7 Apr 2026 | Anthropic **Project Glasswing**: the unreleased model Claude Mythos Preview finds "thousands" of high-severity zero-days (27-year-old OpenBSD bug, 16-year-old FFmpeg bug, FreeBSD RCE CVE-2026-4747). Over 99 % were unpatched at the time. No general release, with access for about 50 partners (AWS, Apple, Google, Microsoft, Linux Foundation …). | ✅ [P2][P3] |
| Apr 2026 | Mozilla fixes 423 security bugs in its April releases, 271 of them found with Mythos Preview. | 📰 [P8] |
| 11 May 2026 | Google GTIG reports a threat actor using a zero-day it believes was **AI-developed** (2FA bypass in an open-source admin tool). | 📰 [P9] |
| 28 Jul 2026 | Anthropic applies the same model class to cryptanalysis (HAWK, reduced-round AES). This is the line that leads to the November/December results. | ✅ [S20] |
| Late Aug 2026 | First documented real intrusions with the framework **ARTEX**. | ⚠️ [P5] |
| 30 Sep 2026 | Google GTIG: exploited vulnerabilities rose from 10.5/month (2025) to **18/month** (Jan–Aug 2026), and zero-days from 8 to 11/month. BeyondTrust CVE-2026-1731 was exploited within 4 days of disclosure. | ✅ [P6] |
| 6 Oct 2026 | Anthropic Cyber Verification Program: tiered access to cyber capabilities. | ✅ [P2] |
| **30 Nov 2026** | **CISA alert "Defending Against Malicious Use of Agentic Offensive Frameworks"** names ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI. These frameworks "do not change the tactics, techniques, and procedures"; they raise speed and scale. "Numerous" incidents across federal, state and critical infrastructure. Co-authored with the Canadian Cyber Centre. Countermeasures: reduce exposure, patch, phishing-resistant MFA, least privilege, central logging. | ✅ [P4] |
| Dec 2026 | Reports put agentic campaigns at "hundreds of organisations in days" and domain admin in 3–4 days (ARTEX: 200+ organisations in 11 days; Cyber Strike AI: 600+ FortiGate devices in 55 countries). These figures are **not** in the CISA alert. | ⚠️ [P5] |

**Why it matters for the crypto story.** The same capability that finds zero-days in FFmpeg is now finding
weaknesses in mathematics. Two days separate the CISA alert on agentic frameworks (30 Nov) from the NSA push on
cryptography (2 Dec). Both say the same thing: *the tactics are not new, but the time to act is shorter.*

## 2. CVE growth: from linear to exponential

Published CVEs per year:

| Year | CVEs | Source |
|---|---|---|
| 2017 | ≈ 14,600 | NVD (approximate, widely cited) |
| 2018 | ≈ 16,500 | NVD (approximate) |
| 2019 | ≈ 17,300 | NVD (approximate) |
| 2020 | ≈ 18,300 | NVD (approximate) |
| 2021 | ≈ 20,100 | NVD (approximate) |
| 2022 | ≈ 25,000 | NVD (approximate) |
| 2023 | 28,816 | NVD [P7] |
| 2024 | 39,953 | NVD [P7][P8] |
| 2025 | 48,151 | NVD [P7] |
| **2026** | **> 100,000** by 13 Nov (VulnCheck count); NVD 89,840 for Jan–Oct | [P10][P8] |

Monthly NVD figures for 2026 [P7]: Jan 4,302 · Feb 4,616 · Mar 6,234 · Apr 5,810 · May 6,936 · Jun 7,942 ·
Jul 9,770 · Aug 12,258 · **Sep 14,933** (Sep 2025: 4,321). The steepening starts in spring 2026, with the
Glasswing/Mythos release.

**Put in perspective:**

- **The volume is not the risk.** About 1.4 % of 2026 CVEs are in VulnCheck's KEV catalogue [P10]. GTIG
  sees only 0.23 % exploited, about 1 in 431 [P6]. CISA KEV additions per 1,000 CVEs fell from 6.5 (2023) to 3.1
  (2026) [P7].
- **But the time to act is shrinking.** The median time from CVE to exploitation fell from 120 days (2025) to
  **80 days (H1 2026)** (VulnCheck). 88 % of exploits using public proof-of-concept code came within **48 hours** (CrowdStrike) [P10].
- **How much of the growth is AI is not measured.** VulnCheck's Bressers thinks AI drives "a majority"
  [P10]. Brandefense and IntruForce decline to estimate a share [P7][P8].
- Counters disagree (NVD, cve.tools, VulnCheck). Never mix them in one chart.

## 3. Recent breaches: almost none through broken cryptography

The major breaches of 2026 almost all have **stolen credentials, phishing / voice phishing, or
unpatched software** as their entry point. In none of the incidents we looked at was a broken
cipher or a compromised certificate the cause [P11][P12].

| Organisation | When | Scale (confirmed unless noted) | Entry point |
|---|---|---|---|
| URSSAF (FR) | Jan 2026 | 12 M employees' data accessed | Partner login stolen in an earlier attack |
| Instructure / Canvas (US) | Apr–May 2026 | claimed ≈ 275 M (unconfirmed) | Extortion by ShinyHunters |
| DentaQuest (US) | May 2026 | 15 M (HHS) | Unauthorised access, ShinyHunters |
| KDDI (JP) | May–Jun 2026 | 12.2 M people, 7.6 M with password | Vulnerability in third-party software |
| MSG Sports (US) | Jun 2026 | ≈ 10 M emails published | Phone phishing to Entra ID (identity) |
| Exact Sciences / Abbott (US) | Jul 2026 | 10.9 M emails (HIBP) | ShinyHunters |
| DriveWealth (US) | Sep 2026 | 30 M (AG filings) | Network access, route unknown |
| Ymirlink (JP) | Oct–Nov 2026 | 47.9 M records | Vulnerability in its own software |
| Arara (JP) | Oct 2026 | 81.3 M email addresses | Web server vulnerability, then credentials |
| FortiBleed | 2026 | SSL-VPN credentials of tens of thousands of FortiGate devices | Credential leak |

Also: phishing-as-a-service ("BlueKit") steals **sessions and passkeys** via browser-in-the-middle
[P11]. KELA counts 49,700+ stolen AI platform session cookies on dark-web markets [P13].

**What follows:** For most people and companies, the bigger risk today is still **login, patching
and the supply chain**, not the cipher. The P-256 news adds a *long-term* risk, because recorded data could
be decrypted later. It also adds a *hard date* (15 March 2027) that breaks websites if nobody acts.

## 4. The common thread

| | Then | Now (2026) |
|---|---|---|
| Finding vulnerabilities | Experts, months | AI agents, hours to days (Glasswing) |
| Exploiting them | Months after disclosure | Median 80 days, often < 48 h with a public PoC |
| Attack campaigns | Human operators | Agentic frameworks, 80–90 % automated |
| Cryptanalysis | Decades per advance | Two AI-assisted results in one week (lattice + classical) |
| Responding | Standards every 5–10 years | Browsers set a 100-day deadline (3 Dec 2026 → 15 Mar 2027) |

**Core message for the website:** The weakened cipher is not the end of the world. It is a symptom.
Everything that relies on slow cycles (certificates, firmware, patch windows, migration plans) is coming
under pressure. Hybrid post-quantum key exchange, crypto agility, phishing-resistant MFA and fast
patching are the answers, and they are the same for all three trends.

## Caveat: P-256 is everywhere

P-256 is not only used in TLS certificates. Passkeys (WebAuthn, mostly ES256), smartcards, EU ID wallets
[P14], code signing, SSH keys, IoT and car keys also use it. **No vendor has said these are
at risk.** If the weakness requires a lot of computation *per key*, it is primarily a problem for
long-lived keys with high value (CA keys, firmware signing), not for every individual passkey. That
is a plausible reading of the vendor actions, not a confirmed one.
