# Landing page: five wording variants

Goal: in the first screen, say **plainly and factually** what the site is about: *what happened* and
*what the impact is*. Each variant has a status line, headline and lede, for programmers and for ELI5.
The two story cards and the countdown stay as they are.

Facts all variants rely on (status 8 Dec 2026):
- 30 Nov: Anthropic publishes a quantum attack on the lattices behind ML-KEM/ML-DSA. CIRG and NIST: real, far too expensive, standards stand.
- 2–5 Dec: US government (NSA, CISA, White House), Anthropic and OpenAI confirm an undisclosed weakness in widely used classical cryptography. Not named, most likely P-256. Post-quantum standards not affected.
- 3–4 Dec: Chrome and Edge distrust P-256 CA keys from 15 Mar 2027. Windows drops P-256 roots 23 Feb 2027.

---

## Chosen wording (decided 8 Dec 2026): Variant 4 structure, Variant 1 explicitness

### Programmers' story

**Status line:** Updated 8 December 2026 · what happened, how certain it is, what follows

**Headline:** Two findings about internet encryption. One to watch. One with a deadline.

**Lede:** In one week, two separate findings about the cryptography that protects the web were published.

**Finding 1 · 30 November · No urgent action, but one to watch**
Anthropic published a quantum attack on the lattice mathematics behind ML-KEM and ML-DSA, the new post-quantum
standards. NIST and the 21 cryptographers of the CIRG say the attack is real but far too expensive to threaten the
standards today. The CIRG expects the attack to be improved. Its advice: keep migrating, choose the highest
security level, and combine schemes built on different mathematics.

**Finding 2 · 2 to 5 December · Deadline 15 March 2027**
The US government (NSA, CISA, White House), Anthropic and OpenAI confirmed a weakness in widely used classical
cryptography. The algorithm has not been named. The evidence points at the P-256 elliptic curve. X25519
(Curve25519) is a possible candidate too: Mozilla counts it among the weaker algorithms, and Filippo Valsorda reads
the NSA advisory as covering it. The post-quantum standards are not affected. Chrome and Edge will stop trusting certificate authorities with P-256 keys on
15 March 2027. Windows removes P-256 root certificates on 23 February.

**Closing line:** This site explains both findings with sources, marks what is confirmed and what is not, and says what
each means for users, administrators and companies.

### ELI5 and short story

**Status line:** 8 December 2026 · what happened this week

**Headline:** Experts found two weak spots in the locks of the internet. One to watch. One with a deadline.

**Weak spot 1 · the new yellow lock · nothing to change now, keep watching**
The trick is real, but far too big to use. Experts think someone will make it smaller, so they keep a close eye on
it and keep spare locks ready.

**Weak spot 2 · the old blue lock · swap by 15 March 2027**
Many websites still use this old lock. Nobody is opening it yet, but browsers will stop accepting it in March.

**Closing line:** Here is what happened, how sure the experts are, and what it means for you. For most people:
keep your phone and computer up to date.

### Matching card and button labels

| Element | Programmers | ELI5 |
|---|---|---|
| Card 1 kicker | Finding 1 · Lattice · 30 November | Weak spot 1 · the yellow lock |
| Card 1 heading | The new standard holds, for now. | The yellow lock holds, for now. |
| Card 1 tags | no urgent action · watch closely · confirmed | nothing to change now · keep watching |
| Card 1 button | Read about finding 1 → | Read the story → |
| Card 2 kicker | Finding 2 · Elliptic curve · 2 to 5 December | Weak spot 2 · the old blue lock |
| Card 2 heading | An old curve is weakened. | The blue lock wobbles. |
| Card 2 tags | deadline 15 March 2027 · algorithm not confirmed | swap by March · not confirmed |
| Card 2 button | Follow finding 2 on the timeline → | See what happened → |
| Countdown | days until Chrome and Edge reject certificate chains with a P-256 CA key | days until browsers stop accepting the old blue lock |
| Page title | Two findings about internet encryption, December 2026 | (same) |

### Why "no urgent action" and not "no action" (checked 8 Dec 2026)

None of the experts we read calls for replacing ML-KEM or ML-DSA now. But the weightiest voices explicitly say to watch, so
"no action needed" would claim more than they do.

| Who | What they say | Framing |
|---|---|---|
| CIRG, 21 cryptographers ([statement](https://cirg.org/statements/1/), 30 Nov) | "At present, the reported attack falls far short of compromising the current NIST standards." "It is reasonable to expect that the attack will be improved." Recommends highest security level, hybrids on different mathematics, agility, diverse standards | not urgent, watch |
| Scott Aaronson ([blog](https://scottaaronson.blog/?p=10405), 30 Nov) | "a major development in cryptanalysis, but not an imminent danger." Constants "can be and often are astronomically improved" | not urgent, watch |
| NIST ([statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), 3 Dec) | "remains confident in the security of our post-quantum cryptography standards". Calls for an aggressively accelerated transition | confident, accelerate |
| Anthropic (quoted by [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/), 1 Dec) | The results "lower our long-term confidence in structured lattices", a "limited signal" | long-term warning |
| Marin Ivezic ([postquantum.com](https://postquantum.com/post-quantum/anthropic-lattice-attack-ml-kem/)) | No key in use is weaker. Treat it "as a reason to finish migrations faster". ML-KEM-768 as the floor, no ML-KEM-512 for long-lived secrets | not urgent, raise the floor |
| Daniele Micciancio (via Fortune) | People "should not panic or delay upgrading their systems" | keep going |
| Filippo Valsorda ([blog](https://words.filippo.io/nsa-advisory/), 2 Dec) | "ML-DSA and ML-KEM are doing fine." The result is "completely theoretical" | nothing new |
| Ben Recht ([argmin](https://www.argmin.net/p/cryptopocalypse), 1 Dec) | "a total nothing result", criticises the embargo | nothing (aimed at the hype) |

Consensus: no urgent change to ML-KEM/ML-DSA deployments, keep migrating, prefer higher security levels and hybrids,
and treat the structured-lattice assumption as less certain than before. That supports your framing.

On the page (applied 8 Dec 2026): the left column holds status line, headline, lede and closing line together.
The finding texts sit in the two cards on the right, under heading and above tags, so nothing is repeated. Page,
og and twitter titles are now "Two findings about internet encryption, December 2026".

---

## Variant 1: News summary
*Tone: like a news agency. Facts first, then the purpose of the site.*

**Status:** Updated 8 December 2026 · sources for every claim

**Headline:** What changed in internet encryption in November and December 2026

**Lede (programmers):** Two separate findings in one week. On 30 November Anthropic published a quantum attack on
the lattice maths behind ML-KEM. Experts say it is real but far too expensive to use. On 2 to 5 December the US
government, Anthropic and OpenAI confirmed a weakness in widely used classical cryptography, most likely the P-256
curve. Chrome and Edge will stop trusting P-256 certificate authorities on 15 March 2027. This site explains what is
known, what is not, and what it means for you.

**Lede (ELI5):** In one week, people found two weak spots in the locks that protect the internet. One is in the new lock
and far too big to use. The other is in an old lock, and browsers will stop accepting it in March. Here is what
happened and what it means for you.

---

## Variant 2: Question and answer
*Tone: picks up the question readers bring with them, and answers it in the first sentence.*

**Status:** 8 December 2026 · the short answer first, details on the following pages

**Headline:** Is internet encryption broken?

**Lede (programmers):** No, but one widely used algorithm is weakened and has a deadline. The US government and two AI
labs confirm a classical weakness, most likely in P-256. Browsers drop P-256 certificate authorities on 15 March 2027.
Separately, a quantum attack on ML-KEM is real but far too expensive to matter today. We explain both findings, what is
confirmed, and what to do.

**Lede (ELI5):** No. But one old lock has a weak spot, and the lock shops want it swapped by March. A trick on the new
lock is real, but far too big to use. Here is what happened, and whether you need to do anything.

---

## Variant 3: Impact first
*Tone: starts with the concrete consequence. Good for admins and executives, and for sharing.*

**Status:** 8 December 2026 · 97 days to the browser deadline

**Headline:** From 15 March 2027, Chrome and Edge reject websites whose certificates rely on P-256.

**Lede (programmers):** The reason: the US government and two AI labs have confirmed an undisclosed weakness in widely used
elliptic-curve cryptography, most likely P-256. About a quarter of new certificates are affected. The post-quantum
standard ML-KEM is safe: a separate quantum attack on it, published on 30 November, is far too expensive to use. Here is
what happened, how sure anyone is, and who needs to act.

**Lede (ELI5):** In March, browsers will stop accepting website ID cards with the old blue stamp. Experts found a weak spot in
that stamp. Most people only need to keep their phone and computer up to date. Here is the whole story.

---

## Variant 4: Two findings, two verdicts
*Tone: structured and sober. Separates the two stories explicitly, which is the most common source of confusion.*

**Status:** 8 December 2026 · what happened, how certain it is, what follows

**Headline:** Two findings about encryption. One needs no action, one has a deadline.

**Lede (programmers):**
**Finding 1, 30 November:** a quantum attack on ML-KEM and ML-DSA, the new post-quantum standards. Real, far too expensive.
NIST and 21 cryptographers: the standards stand. *No action.*
**Finding 2, 2 to 5 December:** a classical weakness in widely used cryptography, confirmed by the US government, Anthropic
and OpenAI, most likely P-256. *Browsers act on 15 March 2027.*
This site explains both, with sources, and says what each means for users, admins and companies.

**Lede (ELI5):** Experts found two tricks. The trick on the new yellow lock is far too big to use, so nothing changes. The trick
on the old blue lock is smaller, so the lock shops will swap it by March. Here is what that means for you.

---

## Variant 5: Purpose of the site
*Tone: says first what the site is and does. Builds trust through transparency about method.*

**Status:** An independent explainer · updated 8 December 2026

**Headline:** What the AI-found weaknesses in encryption mean, explained with sources.

**Lede (programmers):** Since 30 November, Anthropic, OpenAI, the NSA, NIST and the browser makers have published findings and
deadlines about the cryptography that protects the web. We put them in order: what happened when, what is confirmed and
what is rumour, and what it means for the lattice standard ML-KEM, for P-256 certificates, and for anyone running or
using websites.

**Lede (ELI5):** Computers are now helping experts find weak spots in the locks of the internet. We explain, step by step, what
they found, what it means for you, and what you can do.

---

## Recommendation (adopted, see "Chosen wording" above)

**Variant 4 as the structure, with the explicitness of Variant 1.** Variant 4 separates the two findings and gives each a
verdict. That clears up the most common misunderstanding (lattice ≠ P-256). Variant 3 is the best text for
social media and the OG image. Variant 2 works well as the page title for search engines ("Is internet encryption
broken?").

Also consider: rename the page title from "A crack in the lattice?" (story 1 only) to something that covers both stories,
e.g. "Cracks in encryption, December 2026", and update the OG image accordingly.
