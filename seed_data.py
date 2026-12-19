"""Synthetic B2B sales history used to seed Hindsight memory.
Each record is one self-contained deal narrative: stakeholders, objections,
competitors, pricing talk, what failed, and which rebuttal actually closed it."""

SEED_DEALS = [
    {
        "account": "Northwind Logistics",
        "context": "Closed-won enterprise deal, logistics, 450 seats",
        "content": (
            "Account: Northwind Logistics (freight and logistics, 450 seats). Stakeholders: Priya Nair (VP Sales, champion), "
            "Marcus Hale (CISO, blocker), Dana Ortiz (CFO). Competitor mentioned: Salesforce, the incumbent CRM. "
            "Call 1: Marcus raised SOC2 Type II and data residency concerns; our generic security PDF did not work and he went quiet. "
            "Call 2: Dana pushed back on price, saying we were 30 percent above Salesforce renewal quotes. Discounting 15 percent on the call FAILED and signaled weakness. "
            "What WORKED: we sent our SOC2 Type II report plus a 30-minute technical call between Marcus and our security lead, and reframed pricing as "
            "total cost of ownership (we replace 3 add-on tools, saving about 22 percent over 3 years). Dana approved after seeing a one-page TCO sheet. "
            "Outcome: closed-won at a 7 percent discount, 12-month contract with a 90-day pilot clause."
        ),
    },
    {
        "account": "Bluepeak Health",
        "context": "Closed-lost, healthcare, HIPAA objection",
        "content": (
            "Account: Bluepeak Health (healthcare SaaS, 200 seats). Stakeholders: Dr. Anita Rao (COO, champion), Greg Lund (Head of Compliance), Tom Feeney (procurement). "
            "Competitor mentioned: HubSpot, already used by marketing. Greg required a HIPAA BAA and asked about audit logs; we promised it 'in two weeks' and missed the date. "
            "Approach that FAILED: sending a feature-comparison deck against HubSpot, which Greg called 'marketing noise'. Procurement also demanded 25 percent off. "
            "Outcome: closed-lost. Lesson: never promise compliance artifacts without a date owner; lead with the BAA and audit-log sample on the first compliance call."
        ),
    },
    {
        "account": "Crestline Fintech",
        "context": "Closed-won, fintech, pricing pushback and competitor Salesforce",
        "content": (
            "Account: Crestline Fintech (180 seats). Stakeholders: Rahul Mehta (Head of RevOps, champion), Elena Voss (CFO). Competitor mentioned: Salesforce and a rumored HubSpot trial. "
            "Objection: 'Your per-seat price is too high versus HubSpot.' Approach that FAILED: defending list price with feature talk. "
            "Approach that WORKED: offering annual-prepay pricing with a ramped seat schedule (60 seats in Q1, scale to 180 by Q3) and a quantified ROI model showing 6 hours per rep per week saved on CRM admin. "
            "Elena signed after a 20-minute ROI walkthrough. Outcome: closed-won, 11 percent discount tied to prepay, no free extras."
        ),
    },
    {
        "account": "Orion Manufacturing",
        "context": "Closed-won, manufacturing, long cycle, security review",
        "content": (
            "Account: Orion Manufacturing (900 seats, 7-month cycle). Stakeholders: Walter Kim (CIO), Sofia Brandt (IT Security lead), Jason Pike (Sales Director, champion). "
            "Objections: SSO/SAML requirement, SOC2 plus ISO 27001, and fear of migration risk from legacy Salesforce. Competitor mentioned: Salesforce. "
            "Approach that FAILED: pushing for a quick signature before security review finished; Sofia froze the deal for 6 weeks. "
            "Approach that WORKED: a mutual action plan with dated security milestones, a reference call with another manufacturing customer who migrated off Salesforce in 8 weeks, and a paid pilot for one plant. "
            "Outcome: closed-won after pilot success."
        ),
    },
    {
        "account": "Lumen Retail Group",
        "context": "Closed-lost, retail, went with HubSpot on price and speed",
        "content": (
            "Account: Lumen Retail Group (120 seats). Stakeholders: Chloe Park (VP Ecommerce), Brian Voss (IT). Competitor mentioned: HubSpot, with a very low starter bundle. "
            "Objection: 'HubSpot is cheaper and we can launch next week.' We responded with a 20 percent blanket discount on the first call, which FAILED and anchored them low. "
            "We never surfaced implementation timeline or integrations with their Shopify stack. Outcome: closed-lost to HubSpot. "
            "Lesson: against cheap bundled competitors, sell time-to-value and integrations, and show a 2-week quickstart plan instead of discounting."
        ),
    },
    {
        "account": "Atlas Energy Partners",
        "context": "Closed-won, energy, stakeholder alignment and SOC2",
        "content": (
            "Account: Atlas Energy Partners (300 seats). Stakeholders: Karen Zhou (VP Operations, champion), Victor Mendes (CISO), Ian Brooks (CFO). Competitor mentioned: Salesforce renewal coming up in 90 days. "
            "Objections: SOC2 evidence, vendor risk questionnaire (400 questions), and CFO asking for a 3-year price lock. "
            "Approach that WORKED: pre-filled the security questionnaire within 48 hours, gave Victor a trust-center link, and traded the 3-year price lock for a 2-year commitment with a capped 4 percent annual uplift. "
            "Approach that FAILED: sending the CFO a generic ROI deck; he wanted a comparison against his actual Salesforce renewal quote. Outcome: closed-won."
        ),
    },
]

SAMPLE_OBJECTIONS = {
    "Security and SOC2 pushback": (
        "From: Helen Cruz, CISO at Vertex Freight\n\n"
        "Thanks for the demo. Before we go further, we need your SOC2 Type II report and details on data residency. "
        "Our last vendor sent us a generic PDF and it wasted weeks. Also, Salesforce is quoting us a renewal that's quite a bit lower than your proposal."
    ),
    "Pricing vs HubSpot": (
        "From: Sam Ortega, CFO at Brightside Retail\n\n"
        "Honestly your price per seat is almost double what HubSpot quoted us, and they say they can be live in a week. "
        "Unless you can do 25 percent off, I don't see how we justify this to the board."
    ),
}
