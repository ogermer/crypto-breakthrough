# The shared ChatGPT conversation

Link: <https://chatgpt.com/s/t_6b182400076081918078d2068e91ac39> (opened 8 Dec 2026)

## What could be read

- **Prompt:** "Summarize P-256 cryptography changes"
- **The answer did not load** in a logged-out browser ("Diese Antwort konnte nicht geladen werden"). The HTML contains
  only metadata.
- The **social preview image** (og:image) shows the start of the answer:

  > **Cryptography alert: P-256 migration becomes a concrete operational requirement** · 8 December 2026
  >
  > Google and Microsoft are preparing to withdraw trust from certificate authorities using ECDSA P-256. Mozilla is also
  > publicly discussing the possibility that a widely deployed asymmetric cryptosystem may now be vulnerable to
  > well-resourced state actors. These are significant algorithm-specific operational developments that were not
  > covered in the previous alerts. They do not, however, establish a … *(cut off)*

  (Transcribed from the image, the visible part only.)

## Comparison with independent research

| Claim in the share | Finding | |
|---|---|---|
| Google withdraws trust from P-256 CAs | Chrome, 3 Dec, effective 15 Mar 2027 [S1] | ✅ |
| Microsoft too | Edge 15 Mar 2027, Windows roots 23 Feb 2027 [S4][S7] | ✅ |
| Mozilla discusses a vulnerable asymmetric system and state actors | Mozilla blog, 3 Dec, "within reach of well-resourced state actors" [S5] | ✅ |
| "not covered in the previous alerts" | Suggests a series of alerts; the earlier ones probably covered the lattice result and the NSA statement | – |
| "They do not, however, establish a …" | Probably "… public practical break". That matches the state of research (no algorithm or method published) | plausible |

**Conclusion:** The visible part of the share agrees with the primary sources. To use the full answer, it
must be opened while logged in to ChatGPT and copied here, or exported as Markdown.
