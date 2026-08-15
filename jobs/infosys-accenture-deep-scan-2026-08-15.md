# Deep scan: Infosys and Accenture, 15 Aug 2026

Follow-up to `company-target-scan-2026-08-15.md`, which returned nothing usable for Infosys and only consulting-delivery roles for Accenture. Fit gate as amended, including G2b (non-technical, account management and client servicing profile).

## Verification ceiling, stated up front

The session egress policy blocked every primary and secondary source attempted:

`www.accenture.com` · `career.infosys.com` · `www.iimjobs.com` · `www.instahyre.com` · `in.linkedin.com` · `www.naukri.com`

Plus the domains already blocked in the first pass. Nothing was routed around. Everything below that carries a JD was verified through the Indeed job-search API with full description text. Anything sourced only from web search results is marked **lead, unverified** and is not shortlisted.

Search effort: 11 Indeed queries and 4 web searches across both companies, spanning Pune, Bengaluru, Mumbai, Gurgaon, Delhi and Hyderabad, and title variants covering marketing manager, brand, corporate communications, employer branding, product marketing, GTM, client relationship marketing and account management.

---

## Accenture: three passes, and the structural reason the first scan missed them

The first scan searched "Marketing Manager Accenture" and got back the **Accenture Song** consulting practice, tagged `#ACN GN - SONG - MT`. Those are delivery roles: consultants who sell marketing transformation to clients, gated on Adobe and martech certification. All correctly dropped.

Accenture's **own** marketing department is a separate organisation, **Marketing + Communications (M&C)**, and its roles carry plain titles, "Marketing Specialist", "Communications Specialist", with no `#ACN` prefix. That is where the fit is. Reaching it needed the query "Accenture client relationship marketing specialist" rather than any title-led search.

| Role | Location | ATS | Link | Verdict | Keywords matched | Gaps |
|---|---|---|---|---|---|---|
| **Marketing Specialist (CRM Specialist, Client Relationship Marketing), M&C** | Bengaluru **and** Gurugram, same JD, posted 7 Aug 2026 | Workday, `accenture.wd103.myworkdayjobs.com`, high confidence | [Bengaluru](https://to.indeed.com/aa9fpxpsyhd8) · [Gurugram](https://to.indeed.com/aalyywrq8mfx) | **PASS, best fit found in either scan** | client relationship marketing, owning relationships with key stakeholders, leading 1-2 accounts, account cluster support, value-driven content selection, buyer insights, relationship intelligence, measuring marketing against KPIs, cross-functional collaboration | No SynOps for M&C, M+C Plan, MMS, Monday, Writer, LinkedIn Sales Navigator. **No years band stated in the JD**, so level fit is genuinely unknown. No professional services marketing experience. GenAI-in-workflow adoption expected |
| **Communications Specialist, Media Relations, Corporate Communications, "The Agency", CL9** | Bengaluru, posted 13 Aug 2026 | Workday, high confidence | [posting](https://to.indeed.com/aa7dgrdh2p7x) | **PASS, marginal** | writing and editing, message development, translating complex information into accessible copy, editorial standards, managing multiple assignments, working with vendors and contractors, tight deadlines, external messaging across formats | **No media relations experience at all**: no journalist relationships, no press releases or pitches, no AP style, no share-of-voice monitoring. No large global enterprise experience (strongly preferred). Japanese language preferred, not held. Executive ghostwriting not on record. CL9 with 4 to 6 years preferred may be a down-level at 7 yr 7 mo |

CVs: `cvs/accenture-crm-specialist.md`, `cvs/accenture-media-relations.md`.

### Accenture, dropped

| Role | Location | Why |
|---|---|---|
| Marketing Engagement Specialist | Gurugram | **The near miss worth knowing about.** 7 to 11 years, "Any Graduation", so the years band fits exactly and there is no degree barrier, the only role found in either scan with both. But the function is Marketing Operations and Marketing Research Analysis inside Accenture Operations, and it runs rotational shifts. Fails G2b. Logged as a fallback if the shortlist stalls, not recommended |
| IMU-Brand and Marketing Strategist Senior Manager | Delhi NCR, Mumbai, Bengaluru | 12+ years required, MBA or PGDM from premier institutes preferred, direct CXO, promoter, investor and board exposure required. Hard G1 fail |
| Associate Director, Performance Marketing | Bengaluru, Delhi | Seniority, as in the first scan |
| Campaign Management Specialist / Senior Analyst / New Associate; Digital Mktg Advisory Analyst; Inside Sales roles | Bengaluru, Gurugram | Accenture Operations delivery seats, below band or wrong function |
| All `#ACN GN - SONG - MT` roles, including Marketing Transformation Lifesciences | Multiple | Consulting delivery, martech and Adobe gated. G2 and G2b fail |

---

## Infosys: no current opening

Six searches across Pune, Bengaluru and Hyderabad, spanning marketing manager, brand, corporate communications, employer branding, product marketing and GTM. Everything returned was delivery or technology: Team Lead, Lead Analyst Knowledge Services, Senior UI/UX Designer, Process Specialist, Senior Process Executive, Mainframe Performance Specialist, ServiceNow Consultant, OT Security Principal Consultant, Operations Manager.

**Verdict: no marketing-adjacent Infosys opening is discoverable through any channel available to this session.**

That is a statement about reach, not about Infosys. Infosys hires through `career.infosys.com`, which is blocked here and is poorly indexed by third-party boards. Two roles surfaced in web-search result text but could not be opened, so neither is shortlisted:

| Lead, unverified | Source | Why it matters |
|---|---|---|
| Marketing Manager, Bengaluru, 10 to 15 years, product and brand management | Instahyre listing, page blocked | Band is above yours. Likely a drop even if verified |
| Associate Manager, Marketing, Infosys BPM Limited, Bengaluru, 6 to 10 years | iimjobs listing, page blocked | **Band fits.** This is the one to chase manually |

### Infosys ATS

`career.infosys.com/joblist` is the live job list. In-house platform, historically iRecruit, with SmartRecruiters reported for lateral hiring. Not verified this run; the domain is blocked. Confidence remains low.

---

## Where this leaves the pipeline

Five roles now pass, ranked:

1. **Accenture, Marketing Specialist (CRM Specialist)**. Bengaluru or Gurugram. Closest match to an account management and client servicing profile of anything found across all nine companies.
2. **Amazon, Ads Account Manager**. Bengaluru.
3. **EY, Strategic Communications Assistant Manager**. Bengaluru.
4. **Accenture, Communications Specialist, Media Relations**. Bengaluru. Marginal, and the media relations gap is real.
5. **Deloitte USI, Campaign Marketing A&A Deputy Manager**. Hyderabad. Marginal on G2b.

## Actions

1. **Ask Accenture's recruiter for the experience band on the CRM Specialist role before applying.** The JD states none. It is the highest-value unknown in the file.
2. **Chase the Infosys BPM Associate Manager, Marketing lead manually** on `career.infosys.com`. It is the only Infosys role whose band fits, and it cannot be verified from here.
3. Decide on the Accenture media relations role. It has no hard blocker, but it asks for a practice you have not run.
4. MBA status still governs three Deloitte roles from the first scan.
