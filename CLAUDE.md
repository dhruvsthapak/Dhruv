# Dhruv Sthapak Portfolio — Project Knowledge

Single-file portfolio (`index.html` + `og.png`). Deployed at dhruv-sthapak-portfolio.netlify.app (Netlify project 922a95c7-16e6-40e9-ba53-b3467db4bdb3, manual drag-and-drop deploy of both files).

## The one governing principle
**Proof over claims.** Every case study links to a live, published page on the client's or agency's own domain. This is the site's entire positioning. Never add a project without a live URL. Never weaken this.

## Hard content rules — violating these is a failed build
1. No fabricated metrics, invented numbers, or inflated titles. Ever.
2. No results postdated beyond Dhruv's actual involvement.
3. No em dashes anywhere in copy. (En dashes also banned.)
4. Banned words: storytelling, passionate, results-driven, creative thinker, growth hacker, digital ninja, content engine, captured eyes, and similar hype.
5. Ghost-written copy (Beliefs, Field Notes, Reflections, How I Think) must be flagged for Dhruv's explicit approval before shipping. Current versions are ghost-written and NOT yet approved.
6. Do not invent frameworks, diagrams, or processes Dhruv has never run. "How I Think" entries must trace to a real campaign on the page.

## Factual traps already caught — do not reintroduce
- **Learnovate (Brand Aura)**: REMOVED. Published engagement postdates Dhruv's tenure. Do not re-add.
- **Conrad**: Malaysian chef residency at Mikusu, Conrad **Bengaluru**. NOT a Seoul campaign. The live URL slug says "seoul" — that is the agency's real published URL, keep the link, never let the copy say Seoul.
- **Phoenix Palladium**: **Ahmedabad**, "Discover Luxury" campaign. NOT Mumbai.
- **iTeskul**: Pune foreign language school, Google Ads across five languages. NOT generic EdTech content.
- Westin 5.5M and Barukas $40→$13 figures are labeled "as published" because they come from the agency's own case study pages. Keep that label.

## Verified facts
- Dhruv Sthapak, Content & Brand Strategist, 7+ years. B2B, EdTech, FMCG, US D2C, hospitality, agency.
- Current: Key Account Manager, Marketing, PHN Technology (built PHN.LMS, serving IITs/NITs/IIITs).
- Prior: Knowledge Units; Pixelfox, Mumbai (2022–2024); Brand Aura, Pune (2021–2022); Impetus Advertising, Pune (2019–2021).
- Honors: DIGIES Gold, Foxglove Gold, Trendies Gold, Digixx Silver (3× Gold, 1× Silver).
- Contact: sthapakdhruv@gmail.com · linkedin.com/in/dhruv-sthapak · +91 9754979942.
- Open to: Pune, Bangalore, Mumbai, remote. Also freelance brand consulting.
- Verify case study content by fetching the live campaign URLs (in index.html hrefs). This method has caught every factual error so far.

## Locked design system
- Colors: bg #0c0c0d, panel #131314, ink #f3f0ea, ink-soft #a39e95, ink-faint #7d786f, ember #d54b14, ember-soft #f06a31. Paper room: #efe9df bg, #17150f ink, #5a544a soft, #b23c0e deep ember (contrast on light).
- Type: Instrument Serif (display, weight 400 only), Instrument Sans (body), Space Mono (labels/data ONLY, never body copy). Google Fonts.
- IA: Hero → 01 Beliefs → 02 Selected Work → 03 How I Think → 04 Journey → 05 Field Notes (paper room) → 06 Connect.
- Signature element: case study covers styled as a browser window showing the real published URL. This is the memorable device. Protect it.
- Pacing device: Field Notes is the single full-bleed light "paper" section in an otherwise dark site. Only one light room; do not add more.
- Sections numbered 01–06 (arabic). Beliefs indexed i–vi (roman) to avoid numbering collision. Keep two distinct systems.
- Motion: IntersectionObserver reveal only, disabled under prefers-reduced-motion. FORBIDDEN: cursor tracking, follow blobs, glassmorphism, glowing blooms, floating animations, marquee tickers, parallax.
- Aesthetic north: Pentagram, &Walsh, Stripe Press, Monocle. Confident senior creative, never performance-marketer dashboard, never SaaS template.
- The two headliner cover images (Bingo, Phoenix Citadel) are embedded base64. Other covers hotlink agency CDNs with gradient fallbacks via onerror. Never retype base64; extract programmatically with regex when moving between files.

## Working with Dhruv
- Direct and challenging. Lead with concerns, state confidence levels, disagree honestly. Never bury objections.
- He judges renders, not descriptions. Always screenshot (Playwright) before presenting.
- A vague "make it better" means audit first, then fix, then show evidence.
- If he resubmits a prompt without addressing an objection, treat it as a directive to proceed, anchored in verified reality.

## QA protocol (run `python3 qa.py` before every handoff)
1. Playwright headless Chromium, force `.reveal` elements visible via page.evaluate before screenshots (scroll animations blank out headless captures).
2. Structural: broken anchors, exactly one h1, card count (currently 10), all covers href to live http URLs, horizontal overflow at 1280/1024/768/414/390, base64 background renders, balanced divs.
3. Content: zero em/en dashes, banned word scan, "learnovate" must not appear.
4. Mid-viewport hero: h1 stays one line at ≥768px.
5. Visual review of screenshots at every section, desktop + mobile.

## Roadmap (priority order, from BENCHMARK.md)
1. Get Dhruv's veto/approval on all ghost-written copy (blocking).
2. Real campaign imagery for the covers that still use gradients/hotlinks (needs assets from Dhruv, not code).
3. Per-project depth: expand 2–3 headliners toward Context/Problem/Insight/Decision/Execution/Outcome/Reflection, only with Dhruv-verified content.
4. More Field Notes over time (writing depth is the biggest gap vs. the best personal sites).
5. Custom domain, then update canonical + og:url + JSON-LD url.
6. Resume PDF link in Connect once Dhruv supplies the file.
