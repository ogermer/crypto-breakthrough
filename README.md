# Two findings about internet encryption, December 2026

A single-file explainer about the reported (unconfirmed) quantum result on module
lattices. It tells the story twice: explain-like-I'm-five (the default) and for
developers, about ML-KEM and hybrid TLS. A third, short ELI5 story (6 pages) is also there. Switch with the buttons at the top or
`T`, or open the page with `?track=eli5`, `?track=nerd` or `?track=short`.

Open `index.html` in a browser. It needs no server and no network: fonts are
embedded. Step through with the arrow keys or scroll.

- `index.html` is the whole app in English.
- `de.html` is the same app in German (informal „du“). The DE/EN switch at the top right keeps the
  story track and the current page. `og-image-de.jpg` is its preview image, made from `tools/og-image-de.html`.
- `style-directions.html` shows the three visual directions that were considered.
- `tools/embed-fonts.py` re-embeds the fonts into `index.html` (needs network).

Status of the content: 8 December 2026. The first two pages are shared by all three stories: a
status board (both findings, their verdicts, and a countdown to the 15 March 2027 browser deadline) and a
filterable timeline. Their data lives in one place in the script (`STATUS`, `EV`, `NEXT`), so an update
changes both. Next comes "What do I do?": ten roles, from everyday user and parents to sysadmin, executive and researcher, each with what it means, a tickable checklist, deadlines and what not to do (data in the `P` array; `?persona=web-admin` opens one directly). After that, story 1 (the lattice result) begins, followed by story 2 (the old curve, five shared pages: title, known/likely/open, why P-256, two dangers, deadlines). All three stories end with "The bigger picture" (agentic attack frameworks, CVEs per year from NVD, how the 2026 breaches got in) and three shared pages on risks and outlook: the main risks, the window of vulnerability (an exposure chart from the same model as `research/timeline/window_model.py`) and four scenarios. The section name in the bottom bar opens a contents list of every page (key `M`). The research behind the content is in
`research/`, and `rework-mockup.html` shows the planned rework.

Legal: `impressum.html` and `datenschutz.html` are this subdomain's own legal pages (German binding, English courtesy
translation; hosting by Vercel). They are linked from the contents menu and from the footer below the last page;
the Contact link points to swarmsay.com. The page
sets no cookies and loads nothing from other sites; it keeps the chosen story in
local storage.

`links.html` is a separate page with the press reports, research groups (CIRG, CFRG, NIST) and
official pages behind the explainer. It uses the same embedded fonts; `tools/embed-fonts.py`
updates all of them.

Keeping the two languages in step: `index.html` and `de.html` are separate files. Any change to the
content, and above all to the data in the script (`STATUS`, `EV`, `NEXT`, `P`), has to be made in both.
`links.html` exists in English only.
