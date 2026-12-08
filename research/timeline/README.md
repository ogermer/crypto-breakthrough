# Research: the crypto events of November–December 2026

Status: **8 December 2026**. Compiled from the shared ChatGPT summary and independent research
into primary sources (vendor blogs, government statements, the CIRG statement) and press coverage.

## Files

| File | What it holds |
|---|---|
| [timeline.md](timeline.md) | Dated timeline, from the 2024 standards to the deadlines in 2027 and later |
| [recommendations.md](recommendations.md) | How official recommendations changed, by actor, before and after |
| [personas.md](personas.md) | What each kind of reader needs to know and do (10 personas, from everyday user to crypto researcher) |
| [risks-and-outlook.md](risks-and-outlook.md) | Risks, possible developments, scenarios, and an estimate of the window of increased vulnerability ([window_model.py](window_model.py)) |
| [perspective.md](perspective.md) | Context: agentic attack frameworks, CVE growth, the breaches of 2026 |
| [sources.md](sources.md) | Every source, with its date and how far it was checked |
| [chatgpt-share.md](chatgpt-share.md) | What could be read from the shared ChatGPT conversation |

## The short version

There are **two separate stories**, and they are easily confused:

1. **The lattice result (30 November).** Anthropic published four papers with a Lean formalisation. The
   lead paper describes a *quantum* algorithm against structured (module) lattices, the mathematics behind
   ML-KEM and ML-DSA. The CIRG, a panel of 21 cryptographers, calls it real but "galactic": far too
   expensive to threaten the standardised parameter sets. NIST says it remains confident in its
   post-quantum standards. **Verdict: theoretically important, no practical effect today, no urgent action; watch, because the CIRG expects improvements.**

2. **The undisclosed classical advance (2–5 December).** The NSA, CISA and the White House ONCD said
   frontier AI companies had disclosed discoveries that "impact the security of some cryptography currently in
   use". On 5 December Anthropic and OpenAI confirmed that their researchers separately found weaknesses in "some of the
   cryptography that protects the internet", **unrelated to the lattice papers** and **not affecting NIST's
   post-quantum standards**. Neither the algorithm nor the method has been published. The NSA advisory's list
   of excluded algorithms, Schneier's unnamed source and the browser vendors' actions all point at
   **256-bit elliptic curves, above all ECDSA/ECDH P-256**, possibly also Curve25519. That is still an inference,
   not a confirmed public break.

The industry's response to story 2 is concrete:

- **Chrome and Edge** stop trusting CA keys that use ECDSA P-256 on **15 March 2027** (full-page warning).
- **Windows** removes P-256 roots from the Microsoft Trusted Root Program on **23 February 2027**.
- **Google Trust Services** paused ECDSA issuance and revokes its P-256 intermediates within 90 days of 3 December.
- **Mozilla** prefers P-384 over X25519 and P-256 when no hybrid post-quantum key exchange is available. It has set no distrust date.
- **NIST** will publish a "more aggressive" deprecation timeline than IR 8547 (2030/2035).
- **Anthropic, OpenAI and Cloudflare** moved their own post-quantum migrations into 2027.

## Current state of knowledge

| Question | Answer as of 8 Dec 2026 | Confidence |
|---|---|---|
| Is ML-KEM / ML-DSA broken? | No. The lattice attack is asymptotic and far too costly for the standard parameters. | High (CIRG, NIST, Anthropic) |
| Is a widely used classical algorithm weakened? | Yes, according to the US government and two AI labs. Which one is not public. | High that *something* was found |
| Is it P-256? | Probably 256-bit elliptic curves. Inferred from the NSA advisory, Schneier's source, and Chrome/Edge/GTS actions. | Medium |
| Is Curve25519/X25519 affected? | Unknown. Valsorda reads the advisory as covering it too, and Mozilla lists Curve25519 among the "weaker" algorithms. | Low–medium |
| Is RSA broken? | No sign of it. The RSA-2048 rumour was not borne out. Rob Joyce: "There is no break of RSA." RSA-3072 or larger is the recommended alternative. | Medium–high |
| Is there an immediate, widespread threat? | No, according to ONCD/NSA/CISA and the labs. Mozilla calls it an "immediate but narrow threat" to high-value targets from well-resourced state actors. | Medium |
| Does recorded traffic matter? | Yes. Traffic protected only by a weakened curve could be decrypted later. Hybrid X25519MLKEM768 sessions stay protected by ML-KEM. | High (structural argument) |

## Conventions

- **Verified** means read in the primary source (the organisation's own page).
- **Reported** means one or more credible secondary sources, primary not read.
- **Unverified** means a single source, or a claim that conflicts with others. Do not repeat it as fact.
