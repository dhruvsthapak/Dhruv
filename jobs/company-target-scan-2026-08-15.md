# Company target scan, 15 Aug 2026

Scope: 9 named companies. Marketing / GTM / brand / marcomms / employer branding / marketing-adjacent KAM only. India, except Deloitte (India + US). Amazon includes ad sales.

## Method and its limits (read this first)

1. **Direct careers-site access was blocked.** The session egress proxy denied `careers.wipro.com`, `www.amazon.jobs`, `careers.ey.com`, `www.zs.com`. Per proxy policy these are organization denials and were not routed around. Live listings below were sourced through the **Indeed job-search API**, which returned current, dated postings with full JD text. ATS names are therefore reported from **search evidence, not direct page inspection**, and each carries a confidence marker.
2. **CLAUDE.md contains no fit-evaluation gate.** The brief refers to "the fit-evaluation gate already defined in CLAUDE.md". It is not there. CLAUDE.md is the portfolio project spec: proof-over-claims, content rules, design system, QA protocol. Nothing about job fit. I defined a gate below and applied it consistently. **It needs your approval before the next run.**
3. **No existing `/apply` logging convention exists.** No `pipeline.csv`, no `/cvs`, no `/jobs` in this repo before today. I defined a schema. Also needs approval.
4. **No CV file exists in this repo.** Tailored CVs are built from two verified sources only: CLAUDE.md verified-facts block, and your own Indeed resume. No metric, tool, or role was invented.

## Fit gate applied (proposed, unapproved)

| ID | Test | Rule |
|---|---|---|
| G1 | Seniority band | JD required years overlaps 5 to 10. Hard fail at 12+ |
| G2 | Function | Brand, content, campaign, marcomms, GTM, or marketing-adjacent account management. Not automation engineering, not delivery consulting |
| G2b | Non-technical profile | **Added 15 Aug after clarification.** Profile is account management and client servicing, not technical. Roles whose core is martech ownership, platform administration or data engineering fail, even when the title says marketing. Paid media and campaign analytics are hands-on at a marketer's level and count; owning the martech stack does not |
| G3 | Location | Pune first. Bangalore, Mumbai, Noida, Gurgaon, Delhi, Hyderabad, remote acceptable |
| G4 | Hard requirements | No mandatory degree, certification, or authorization you do not hold |
| G5 | Proof overlap | At least half the JD core skill list maps to verified experience |

Baseline: 7 yr 7 mo (Jan 2019 to Aug 2026). BBA (DAVV) + B.Tech (MIT ADT). **No MBA, no Master's.** Verified stack: Meta Ads, Google Ads (Search/Display/PMax), GA4, Looker Studio, Tableau, Asana, JIRA, Hootsuite, Sprout Social, WordPress, Click to WhatsApp. **No Marketo, Eloqua, SFMC, Salesforce, Demandbase, Adobe, Power BI, Muck Rack, Meltwater.**

## Shortlist

Ranked best to worst after the non-technical clarification.

| Company | Role | Location | ATS | Link | Fit Verdict | JD Keywords Matched | Gaps |
|---|---|---|---|---|---|---|---|
| Amazon | Ads Account Manager, Amazon Advertising | Bengaluru | Amazon in-house (`amazon.jobs`), high confidence | [posting](https://to.indeed.com/aaljbnrw7zdr) | **PASS, strongest** | advertiser relationships, first-class service, campaign execution end to end, performance analysis against KPIs, optimization, renewal rate, QBR co-lead, revenue goal ownership, SEM, ad agency domain, Excel, PowerPoint | No Amazon Ads / ACoS / DSP experience. No e-commerce or marketplace experience. Google Ads certification is an "added benefit", hands-on Google Ads verified but cert status unverified |
| EY | Strategic Communications professional, Assistant Manager, GDS OPS BMC (req 1710206) | Bengaluru | SAP SuccessFactors RMK (`careers.ey.com/ey/search/?q=&locationsearch=` URL pattern), medium-high confidence | [posting](https://to.indeed.com/aapwdhqrzxtw) | **PASS, marginal** | copywriting, editing, content development, campaign design, multi-audience messaging, social media channels, events, agency/vendor coordination, senior stakeholder advisory, project management, measurement | JD floor is 8 years, you are at 7 yr 7 mo, about 6 months short. Role leans **internal** communications in a 70,000-person matrix org; your comms experience is agency and client-side, not corporate internal comms. No technical requirement, so G2b is clean here |
| Deloitte India (USI) | Specialist Deputy Manager, Brand Marketing & Communication, Campaign Marketing A&A (req 361008) | Hyderabad | Taleo / `apply.deloitte.com` (unconfirmed, site not reachable) | [posting](https://to.indeed.com/aayf8v7g7bm6) | **PASS, downgraded to marginal on G2b** | integrated campaigns, paid advertising, SEO/SEM, social, email segmentation, demand generation, agency relationships, media mix, budget ownership, ROI, funnel analysis, content strategy, brand messaging consistency, stakeholder engagement | MBA preferred, you have none. Power BI, SharePoint, Power Automate not in stack. **JD carries real marketing-operations weight**: lead scoring models, funnel instrumentation, SEO/SEM bid strategy, workflow automation. Sits at the edge of G2b. US-shift hybrid, availability to 11 p.m. |

## Dropped, with reasons

| Company | Role | Location | Verdict | Why |
|---|---|---|---|---|
| Wipro | Senior Marketing Manager, Sector Growth, Tech New Age | Bengaluru | DROP | G1 hard fail: 12+ years required. Also mandates hands-on SFDC, Marketo, Demandbase, ITSMA, Adobe. None verified |
| Deloitte India | Specialist Manager, Strategic Marketing A&A (req 361023) | Hyderabad | DROP | G1 fail: 10 to 12 years, plus people-management track record. Genuine stretch, not a near miss |
| Deloitte India | Specialist Assistant Manager, External Communication, BMC (req 361006) | Hyderabad | DROP | G4 hard fail: **Master's in Communications, English, PR or Journalism is a required qualification**, not preferred. Muck Rack and Meltwater also listed as required tooling. Years band (5 to 7) would have fit |
| Deloitte India | Specialist, Client Account Management (req 361818) | Hyderabad | DROP | Checked specifically because it is the closest title match to the account-management profile. G4 hard fail: **full-time MBA is a required qualification**, plus 2 to 3 years supervising teams. Years band (8 to 10) and the work itself, account planning, client relationship management, pipeline and pursuit support, would otherwise have been the best fit on this list. Shift is 6:30 a.m. to 3:30 p.m. Reopen immediately if an MBA lands |
| Deloitte India | Specialist, Marketing Engagement (req 362128) | Hyderabad | DROP | G5 fail: role is Marketo/Eloqua/SFMC automation ownership, 3 to 5 years. None of that stack is verified, and the band sits below yours |
| Deloitte US | Senior Consultant Product Marketer; Portfolio Marketer; Campaign Marketer Manager; Healthcare Marketing Strategy Manager | New York / Jericho, NY | DROP | G4 hard fail: US work authorization. India-based, no visa on record. Openings do exist and are well paid ($116K to $322K posted); revisit only with a sponsorship route |
| Amazon | Ad Sales Manager, Amazon Ads (LCS) | Bengaluru | DROP | Two of four basic quals unmet: DSP/ad network sales experience, Salesforce CRM. Quota-carrying CXO-facing sales role, not marketing |
| Accenture | Associate Director, Performance Marketing | Bengaluru | DROP | Seniority. AD band sits well above 7 years. Not evaluated in depth, per per-company effort cap |
| Accenture | SONG MT roles: Gen AI Brand & Creative Senior Manager, Adobe Content Strategy Senior Manager, Marketing Automation Manager/Associate Manager/Analyst, Lifecycle CRM Campaign Manager, Customer Lifecycle Manager Growth, Digital Marketing Social Media Consultant | Bengaluru | DROP | G2 fail: these are **consulting delivery** roles selling marketing services to clients, gated on Adobe and marketing-automation certification, not corporate marketing seats |
| TCS | No marketing-adjacent opening surfaced | Pune, Mumbai | **No current opening found** | Two searches, zero returns. TCS routes almost everything through iBegin, which is not indexed by third-party boards. Recheck directly at `ibegin.tcsapps.com` |
| Infosys | No marketing-adjacent opening surfaced | Bangalore | **No current opening found** | Search returned unrelated employers only |
| PwC India | Three untitled listings, "Manager", "Senior Manager", "Senior Associate", Mumbai | Mumbai | **Insufficient data** | Postings carry no function label and no JD detail. Cannot be fit-tested. Recheck at `pwc.wd3.myworkdayjobs.com` |
| ZS | No marketing-adjacent opening surfaced | Pune, Gurgaon | **No current opening found** | Two searches, zero returns. Careers portal is `jobs.zs.com` |

## ATS register

| Company | Careers URL | ATS | Confidence |
|---|---|---|---|
| TCS | `ibegin.tcsapps.com/candidate/`, listed from `tcs.com/careers/india` | iBegin, TCS in-house | High, URL surfaced in search |
| Infosys | `career.infosys.com` | In-house (iRecruit); SmartRecruiters reported for lateral hiring | Low, vendor not verified |
| Wipro | `careers.wipro.com` | Phenom People | Low to medium, reported not verified. Domain egress-blocked |
| Accenture | `accenture.wd103.myworkdayjobs.com/AccentureCareers` | **Workday** | High, Workday-hosted URL surfaced directly |
| Deloitte | `apply.deloitte.com`, India via `jobsindia.deloitte.com` | Oracle Taleo | Low, not verified this run |
| PwC India | `pwc.wd3.myworkdayjobs.com` | Workday | Medium, not verified this run |
| EY | `careers.ey.com` | SAP SuccessFactors RMK | Medium-high, URL pattern is SuccessFactors-specific. Domain egress-blocked |
| ZS | `jobs.zs.com` | Not determined | Low |
| Amazon | `amazon.jobs` | Amazon in-house | High |

## Outputs

- `cvs/deloitte-campaign-marketing.md`
- `cvs/amazon-ads-account-manager.md`
- `cvs/ey-strategic-comms.md`
- `pipeline.csv`, 3 rows

No applications submitted. No cover letters written.

## Open decisions for you

1. Approve or rewrite the fit gate, including the G2b non-technical test added after clarification, then it goes into CLAUDE.md so future runs are consistent.
2. Approve the `pipeline.csv` schema.
3. Confirm whether you hold a Google Ads certification. It changes the Amazon CV.
4. **Confirm MBA status.** This is now the single highest-leverage fact in the file. A full-time MBA reopens Deloitte Client Account Management (req 361818), which on the work itself is the best-matched role found, and strengthens the two other Deloitte listings.
5. The B.Tech stays listed in every CV because it is a real qualification, but no CV positions you as a technical candidate. If you would rather it came off entirely, say so.
5. TCS, Infosys, PwC, ZS need a manual pass on their own portals. Third-party indexing does not reach them.
