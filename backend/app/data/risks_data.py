"""Illustrative risk intelligence dataset (2026-2031) for Future Risk Radar 2031.

NOTE: All scenarios, likelihood estimates, and impact scores are illustrative demo
assessments synthesized from general present-day technology trends. They are NOT
confirmed predictions or empirical forecasts.
"""

from typing import Dict, List
from app.models.risk import CATEGORIES_META
from app.schemas.risk import EvidenceItem, PreparednessByAudience, RiskItem
from app.services.scoring import (
    classify_confidence,
    classify_likelihood,
    classify_severity,
    compute_score_breakdown,
)

CATEGORY_NAME_MAP: Dict[str, str] = {
    c["slug"]: c["name"] for c in CATEGORIES_META
}


def _build_risk(
    *,
    id: str,
    title: str,
    short_teaser: str,
    description: str,
    category: str,
    emergence_year: int,
    emergence_window: str,
    epistemic_stage: str,
    likelihood_score: int,
    impact_score: int,
    confidence_score: int,
    verified_evidence_summary: str,
    potential_future_scenario: str,
    uncertainty_and_limitations: str,
    evidence_and_references: List[dict],
    affected_population: List[str],
    early_warning_indicators: List[str],
    recommended_mitigation_steps: List[str],
    preparedness_by_audience: dict,
) -> RiskItem:
    breakdown = compute_score_breakdown(
        likelihood_score=likelihood_score,
        impact_score=impact_score,
        confidence_score=confidence_score,
    )
    return RiskItem(
        id=id,
        title=title,
        short_teaser=short_teaser,
        description=description,
        category=category,
        category_name=CATEGORY_NAME_MAP[category],
        emergence_year=emergence_year,
        emergence_window=emergence_window,
        epistemic_stage=epistemic_stage,
        likelihood_score=likelihood_score,
        likelihood_label=classify_likelihood(likelihood_score),
        impact_score=impact_score,
        impact_severity=classify_severity(impact_score),
        confidence_score=confidence_score,
        confidence_level=classify_confidence(confidence_score),
        composite_score=breakdown.composite_score,
        verified_evidence_summary=verified_evidence_summary,
        potential_future_scenario=potential_future_scenario,
        uncertainty_and_limitations=uncertainty_and_limitations,
        evidence_and_references=[EvidenceItem(**e) for e in evidence_and_references],
        affected_population=affected_population,
        early_warning_indicators=early_warning_indicators,
        recommended_mitigation_steps=recommended_mitigation_steps,
        preparedness_by_audience=PreparednessByAudience(**preparedness_by_audience),
        is_illustrative_demo=True,
    )


RISKS_DATASET: List[RiskItem] = [
    # =========================================================================
    # 1. DIGITAL SAFETY
    # =========================================================================
    _build_risk(
        id="ds-ai-identity-impersonation",
        title="AI-Powered Identity Impersonation",
        short_teaser="Real-time voice and video cloning eroding trust in personal and enterprise identity checks.",
        description=(
            "Low-latency voice synthesis and video face-swapping allow attackers to mimic executives, "
            "family members, or support agents across live phone calls, messaging apps, and video conferences."
        ),
        category="digital-safety",
        emergence_year=2026,
        emergence_window="2026–2028",
        epistemic_stage="existing_risk",
        likelihood_score=86,
        impact_score=84,
        confidence_score=82,
        verified_evidence_summary=(
            "Verified present-day evidence: Consumer fraud advisories and enterprise incident reports "
            "already document voice-cloning scams and live video impersonation used to authorize "
            "fraudulent wire transfers and bypass voice-based knowledge verification."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2029 scenario: Real-time multimodal persona agents automate thousands of "
            "simultaneous, context-aware social engineering conversations tailored from scraped public profiles."
        ),
        uncertainty_and_limitations=(
            "Exact global financial loss attribution is incomplete due to underreporting. Defensive adoption "
            "of hardware passkeys and cryptographic content provenance (e.g., C2PA) could materially reduce exposure."
        ),
        evidence_and_references=[
            {
                "label": "Observed real-time voice cloning fraud patterns",
                "source_type": "observed_incident",
                "summary": "Documented enterprise and consumer scams using short audio samples to mimic trusted contacts.",
                "verified_present_day": True,
            },
            {
                "label": "Biometric & liveness spoofing research",
                "source_type": "technical_benchmark",
                "summary": "Security evaluations show basic audio/video checks struggle against modern generative synthesis.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative 2028 automated persona scaling",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario modeling lower cost-per-attack when generative voice combines with autonomous CRM scraping.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Everyday consumers & older adults",
            "Finance & treasury teams",
            "Remote-first organizations",
            "Customer support & identity verification desks",
        ],
        early_warning_indicators=[
            "Rise in account-recovery bypass incidents citing voice/video verification",
            "Urgent out-of-band payment requests avoiding secondary confirmation channels",
            "Sub-second voice synthesis tools bundled into commodity phishing kits",
        ],
        recommended_mitigation_steps=[
            "Adopt FIDO2/WebAuthn passkeys and phishing-resistant MFA for sensitive accounts.",
            "Enforce dual-channel out-of-band approval for wire transfers and credential resets.",
            "Establish family or team safe-words for emergency financial or access requests.",
            "Deploy cryptographic media provenance and device-attestation checks where supported.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Enable phishing-resistant MFA (passkeys or authenticator apps) instead of SMS or voice codes.",
                "Agree on a shared verbal safe-word with close family members for urgent money requests.",
                "Verify unexpected calls by hanging up and dialing a known saved number.",
            ],
            "students": [
                "Lock down public social media voice/video clips to reduce raw cloning material.",
                "Never share campus portal MFA approvals triggered unexpectedly.",
            ],
            "businesses": [
                "Require out-of-band callback verification for any payment or vendor-bank change.",
                "Remove voice-only authentication from helpdesk password-reset workflows.",
            ],
            "educational_institutions": [
                "Train financial aid and registrar staff on deepfake impersonation scripts.",
                "Use signed institutional portals rather than phone approvals for transcript or fee changes.",
            ],
            "urban_communities": [
                "Run community digital-literacy workshops focused on grandparent/emergency scams.",
                "Provide local senior centers with simple call-verification checklists.",
            ],
        },
    ),
    _build_risk(
        id="ds-deepfake-enabled-fraud",
        title="Deepfake-Enabled Fraud & Synthetic KYC Bypass",
        short_teaser="Synthetic documents and synthetic faces threatening digital onboarding, banking, and commerce.",
        description=(
            "High-resolution synthetic identity documents paired with virtual-camera injection can probe "
            "Know-Your-Customer (KYC) onboarding, insurance claims, and marketplace trust systems at scale."
        ),
        category="digital-safety",
        emergence_year=2027,
        emergence_window="2026–2029",
        epistemic_stage="developing_trend",
        likelihood_score=78,
        impact_score=80,
        confidence_score=74,
        verified_evidence_summary=(
            "Verified present-day evidence: Financial crime and identity-verification providers report "
            "measurable growth in virtual-camera injection attacks and synthetic identity document templates."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2030 scenario: Coordinated fraud rings test millions of synthetic applicants "
            "against small fintechs and public benefit portals lacking hardware-backed identity checks."
        ),
        uncertainty_and_limitations=(
            "Detection arms races evolve rapidly; widespread rollout of verifiable digital wallets (e.g., mDL) "
            "could blunt document-forgery effectiveness by 2029."
        ),
        evidence_and_references=[
            {
                "label": "Virtual camera & injection attack telemetry",
                "source_type": "institutional_report",
                "summary": "Identity-verification audits highlight camera-feed tampering overtaking physical photo spoofing.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative synthetic-KYC scale scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Demo projection assuming automated template generation targets under-resourced onboarding pipelines.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Digital banks & fintech platforms",
            "Public benefit & tax agencies",
            "Insurance providers",
            "Victims of synthetic identity credit abuse",
        ],
        early_warning_indicators=[
            "Spikes in onboarding attempts with identical device fingerprints or metadata anomalies",
            "Higher false-claim rates featuring AI-edited damage imagery in insurance workflows",
            "Proliferation of automated KYC-bypass services on illicit marketplaces",
        ],
        recommended_mitigation_steps=[
            "Combine device-integrity attestation with active liveness and document NFC/chip verification.",
            "Monitor velocity anomalies across IP, device, and facial-embedding clusters.",
            "Provide rapid identity-freeze and dispute workflows for affected consumers.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Place credit freezes with major bureaus if not actively applying for loans.",
                "Review bank and government benefit statements monthly for unfamiliar activity.",
            ],
            "students": [
                "Avoid uploading ID photos to unverified gig, scholarship, or rental websites.",
            ],
            "businesses": [
                "Audit onboarding flows for virtual-camera injection and metadata stripping.",
                "Require secondary verification for high-value account openings or claim payouts.",
            ],
            "educational_institutions": [
                "Add anomaly detection to online admissions and financial-aid disbursement pipelines.",
            ],
            "urban_communities": [
                "Establish municipal fraud-reporting helplines that support rapid identity-theft recovery.",
            ],
        },
    ),
    _build_risk(
        id="ds-autonomous-cyber-threats",
        title="Autonomous Cyber Threats & Vulnerability Discovery",
        short_teaser="Agentic software accelerating vulnerability discovery, exploit chaining, and adaptive intrusion.",
        description=(
            "Autonomous coding and reasoning agents can scan repositories, identify misconfigurations, "
            "craft tailored payloads, and adapt lateral movement faster than manual incident-response cycles."
        ),
        category="digital-safety",
        emergence_year=2029,
        emergence_window="2028–2031",
        epistemic_stage="speculative_scenario",
        likelihood_score=64,
        impact_score=91,
        confidence_score=58,
        verified_evidence_summary=(
            "Verified present-day evidence: Frontier AI evaluations demonstrate growing capability in "
            "solving capture-the-flag challenges and assisting defenders and researchers with patch analysis."
        ),
        potential_future_scenario=(
            "Illustrative 2029–2031 scenario: Fully autonomous intrusion agents continuously probe unpatched "
            "edge devices and SaaS APIs, compressing exploit windows from weeks to minutes."
        ),
        uncertainty_and_limitations=(
            "High uncertainty: AI-assisted defensive patching and automated code hardening are advancing "
            "in parallel, making the net offense-defense balance difficult to quantify."
        ),
        evidence_and_references=[
            {
                "label": "AI cyber capability benchmark evaluations",
                "source_type": "technical_benchmark",
                "summary": "Public security benchmarks show steady gains in automated vulnerability reproduction.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative machine-speed intrusion scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Speculative 2030 scenario assuming unpatched SMB and municipal networks lag automated patching.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Small & medium businesses without 24/7 SOCs",
            "Municipal utilities & hospital IT teams",
            "Open-source maintainers & cloud tenants",
        ],
        early_warning_indicators=[
            "Decreasing time-to-exploit after public CVE disclosures",
            "Adaptive phishing and reconnaissance traffic exhibiting programmatic iteration",
            "Shortages of automated remediation tools in legacy infrastructure sectors",
        ],
        recommended_mitigation_steps=[
            "Automate dependency patching and vulnerability scanning across CI/CD and edge appliances.",
            "Enforce least-privilege network segmentation and immutable offline backups.",
            "Adopt AI-assisted defensive triage and continuous attack-surface monitoring.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Enable automatic OS, browser, and router firmware updates.",
                "Use a password manager with unique passwords per service.",
            ],
            "students": [
                "Learn secure-coding basics and never commit API keys or secrets to public repos.",
            ],
            "businesses": [
                "Implement automated patch SLAs for internet-facing services and test offline backup restores quarterly.",
                "Segment critical operational networks from general corporate IT.",
            ],
            "educational_institutions": [
                "Isolate campus research and administrative networks and require MFA for VPN/admin access.",
            ],
            "urban_communities": [
                "Fund shared regional cybersecurity operations centers (SOCs) for small municipalities.",
            ],
        },
    ),

    # =========================================================================
    # 2. CLIMATE & ENVIRONMENT
    # =========================================================================
    _build_risk(
        id="cl-ai-infrastructure-energy",
        title="AI Infrastructure Energy & Water Consumption",
        short_teaser="Rapid data-center growth straining local power grids, cooling water, and decarbonization timelines.",
        description=(
            "Large-scale training and always-on inference clusters increase concentrated electricity demand "
            "and evaporative water usage, potentially delaying coal/gas retirements in constrained regions."
        ),
        category="climate",
        emergence_year=2026,
        emergence_window="2026–2029",
        epistemic_stage="existing_risk",
        likelihood_score=84,
        impact_score=79,
        confidence_score=80,
        verified_evidence_summary=(
            "Verified present-day evidence: Grid operators and energy agencies have documented steep "
            "localized load-growth forecasts tied to hyperscale data centers and multi-year interconnection queues."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2030 scenario: Uncoordinated data-center clustering in water-stressed or "
            "fossil-heavy grids drives peak electricity price spikes and municipal water allocation conflicts."
        ),
        uncertainty_and_limitations=(
            "Hardware efficiency gains, model distillation, liquid cooling, and clean-energy PPAs could "
            "substantially alter net emissions per query by 2030."
        ),
        evidence_and_references=[
            {
                "label": "Regional grid load & interconnection studies",
                "source_type": "institutional_report",
                "summary": "Public utility filings reflect rising data-center megawatt demand in key hubs.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative 2028 grid-strain scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario exploring conflict between rapid compute buildout and clean-grid capacity.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Grid ratepayers in data-center corridors",
            "Drought-prone agricultural & urban watersheds",
            "Utilities managing peak-load reliability",
        ],
        early_warning_indicators=[
            "Extended utility interconnection backlogs exceeding 3–5 years",
            "Fossil-plant life extensions explicitly citing data-center load growth",
            "Local moratoriums or zoning disputes over cooling-water permits",
        ],
        recommended_mitigation_steps=[
            "Mandate transparent facility-level energy, carbon, and water reporting.",
            "Right-size models via quantization/distillation instead of defaulting to frontier models.",
            "Co-locate flexible compute workloads with surplus renewable generation and closed-loop cooling.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Use lightweight tools for routine tasks and support transparent energy disclosures.",
            ],
            "students": [
                "Profile compute usage in ML coursework and practice efficient model training.",
            ],
            "businesses": [
                "Route routine AI workloads to smaller efficient models and evaluate cloud providers' hourly clean-energy matching.",
            ],
            "educational_institutions": [
                "Adopt shared campus compute quotas and green-computing guidelines in AI labs.",
            ],
            "urban_communities": [
                "Require closed-loop cooling and dedicated grid-upgrade funding in municipal data-center zoning.",
            ],
        },
    ),
    _build_risk(
        id="cl-resource-pressure",
        title="Technology-Related Critical Resource Pressure",
        short_teaser="E-waste escalation and concentrated mineral extraction for chips, batteries, and edge hardware.",
        description=(
            "Shorter hardware refresh cycles driven by on-device AI upgrades and electrification accelerate "
            "demand for gallium, cobalt, copper, and rare earths while outpacing formal recycling capacity."
        ),
        category="climate",
        emergence_year=2028,
        emergence_window="2027–2031",
        epistemic_stage="developing_trend",
        likelihood_score=74,
        impact_score=76,
        confidence_score=71,
        verified_evidence_summary=(
            "Verified present-day evidence: Global e-waste volumes continue to grow faster than documented "
            "recycling rates, while supply chains for semiconductor and battery minerals remain geographically concentrated."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2031 scenario: Rapid AI-PC and IoT replacement waves trigger supply bottlenecks "
            "and hazardous informal e-waste dumping in regions lacking extended producer responsibility."
        ),
        uncertainty_and_limitations=(
            "Alternative battery chemistries, right-to-repair laws, and urban-mining recovery tech could "
            "mitigate primary extraction pressure."
        ),
        evidence_and_references=[
            {
                "label": "Global e-waste & mineral supply tracking",
                "source_type": "institutional_report",
                "summary": "Documented gap between annual electronics discard volume and formal material recovery.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative hardware-refresh surge",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario assessing accelerated replacement cycles from on-device AI hardware requirements.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Mining & informal e-waste communities",
            "Hardware-dependent SMEs & schools",
            "Clean-energy & electronics supply chains",
        ],
        early_warning_indicators=[
            "Falling average replacement lifetimes for laptops, phones, and servers",
            "Price volatility in specialty semiconductor gases and critical metals",
            "Low formal e-waste collection rates in fast-growing consumer markets",
        ],
        recommended_mitigation_steps=[
            "Extend device lifecycles through modular repairability and 5+ year software support.",
            "Enforce certified e-waste take-back and mineral-recovery programs.",
            "Prioritize refurbished hardware in public procurement and education.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Repair and keep devices longer; recycle electronics only through certified e-waste programs.",
            ],
            "students": [
                "Choose repairable or refurbished electronics and support campus repair cafes.",
            ],
            "businesses": [
                "Extend corporate laptop/server refresh cycles by 12–24 months and require certified IT asset disposition.",
            ],
            "educational_institutions": [
                "Procure modular student devices with guaranteed spare-parts availability.",
            ],
            "urban_communities": [
                "Provide convenient neighborhood e-waste drop-off days and right-to-repair tool libraries.",
            ],
        },
    ),
    _build_risk(
        id="cl-smart-infra-climate-vuln",
        title="Smart Infrastructure Climate Vulnerabilities",
        short_teaser="Extreme heat, floods, and grid instability disrupting sensor-heavy climate & utility networks.",
        description=(
            "Connected water, transit, and microgrid systems rely on continuous power, fiber, and edge sensors "
            "that can fail simultaneously during severe climate events unless designed for graceful offline fallback."
        ),
        category="climate",
        emergence_year=2030,
        emergence_window="2028–2031",
        epistemic_stage="speculative_scenario",
        likelihood_score=62,
        impact_score=86,
        confidence_score=60,
        verified_evidence_summary=(
            "Verified present-day evidence: Recent extreme heatwaves and flood events have demonstrated how "
            "cascading power and telecom outages degrade digital emergency coordination."
        ),
        potential_future_scenario=(
            "Illustrative 2029–2031 scenario: Compound heat-and-storm events knock out centralized cloud "
            "telemetry, leaving automated floodgates, transit signals, or cold-chain clinics stuck in failure modes."
        ),
        uncertainty_and_limitations=(
            "Resilience outcomes vary dramatically by city depending on microgrid islanding, manual overrides, "
            "and physical hardening investments."
        ),
        evidence_and_references=[
            {
                "label": "Post-disaster power and telecom outage reviews",
                "source_type": "observed_incident",
                "summary": "Public infrastructure reviews show telecom/power interdependencies during extreme weather.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative 2030 compound-outage scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Speculative stress test modeling cloud-dependent urban infrastructure under extreme weather.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Coastal & heat-vulnerable urban neighborhoods",
            "Emergency response & utility operators",
            "Patients reliant on powered home medical devices",
        ],
        early_warning_indicators=[
            "Critical public controls lacking tested manual or local-offline fallback modes",
            "Rising frequency of multi-day substation or fiber-hub weather disruptions",
        ],
        recommended_mitigation_steps=[
            "Design every smart utility system with local edge autonomy and physical manual overrides.",
            "Harden backup power for neighborhood cooling centers, clinics, and telecom towers.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Maintain an offline emergency kit (battery bank, offline maps, paper contacts, 72-hour water).",
            ],
            "students": [
                "Know campus emergency muster points and offline alert protocols.",
            ],
            "businesses": [
                "Audit single points of failure across cloud connectivity, cold storage, and backup generators.",
            ],
            "educational_institutions": [
                "Ensure campus buildings can function as resilient cooling/shelter hubs with local backup power.",
            ],
            "urban_communities": [
                "Require manual fail-safe certification and microgrid backup for critical flood/transit controls.",
            ],
        },
    ),

    # =========================================================================
    # 3. FUTURE OF WORK
    # =========================================================================
    _build_risk(
        id="fw-ai-job-displacement",
        title="AI-Driven Job Displacement & Entry-Level Compression",
        short_teaser="Automation of routine cognitive and administrative tasks shrinking traditional entry-level ladders.",
        description=(
            "Generative and workflow-automation systems increasingly absorb entry-level drafting, coding, "
            "support triage, and back-office processing, potentially reducing junior hiring pipelines."
        ),
        category="future-of-work",
        emergence_year=2027,
        emergence_window="2026–2029",
        epistemic_stage="developing_trend",
        likelihood_score=80,
        impact_score=83,
        confidence_score=72,
        verified_evidence_summary=(
            "Verified present-day evidence: Labor-market analyses show rapid enterprise adoption of AI copilots "
            "in customer service, copywriting, and software workflows, with early signs of shifting task mixes."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2030 scenario: Organizations retain senior reviewers while cutting junior "
            "headcount, creating a mid-career talent pipeline shortage alongside localized displacement."
        ),
        uncertainty_and_limitations=(
            "Macroeconomic job counts depend heavily on new-task creation, regulation, and whether firms "
            "reinvest productivity gains into expansion rather than headcount cuts."
        ),
        evidence_and_references=[
            {
                "label": "Enterprise task-exposure and hiring studies",
                "source_type": "institutional_report",
                "summary": "Economic studies identify high task overlap in clerical, support, and junior analytical roles.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative entry-level pipeline compression",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario examining long-term mentorship gaps if junior apprenticeships shrink.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Recent graduates & early-career workers",
            "Customer support & administrative staff",
            "Content, translation, and routine coding roles",
        ],
        early_warning_indicators=[
            "Declining ratio of entry-level to senior job postings in knowledge industries",
            "Restructuring announcements attributing hiring freezes to AI workflow automation",
        ],
        recommended_mitigation_steps=[
            "Redesign apprenticeships around judgment, verification, client empathy, and domain integration.",
            "Pair AI deployment with funded reskilling and internal mobility pathways.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Build cross-functional skills in problem framing, quality verification, and stakeholder communication.",
                "Maintain a diversified professional network and portable portfolio of real outcomes.",
            ],
            "students": [
                "Seek internships, research, and hands-on projects that require human judgment beyond prompt output.",
            ],
            "businesses": [
                "Preserve junior mentorship pipelines so future senior leaders have foundational experience.",
                "Involve frontline workers early in designing AI-assisted workflows.",
            ],
            "educational_institutions": [
                "Update career curricula to pair domain mastery with critical evaluation of automated tools.",
            ],
            "urban_communities": [
                "Invest in regional mid-career transition stipends and applied technical retraining centers.",
            ],
        },
    ),
    _build_risk(
        id="fw-skills-obsolescence",
        title="Accelerated Skills Obsolescence",
        short_teaser="Tooling and workflow half-lives shrinking faster than traditional degree and training cycles.",
        description=(
            "As software interfaces, agentic workflows, and industry standards evolve every 12–18 months, "
            "workers without continuous learning support risk rapid credential and skill mismatch."
        ),
        category="future-of-work",
        emergence_year=2026,
        emergence_window="2026–2028",
        epistemic_stage="existing_risk",
        likelihood_score=85,
        impact_score=74,
        confidence_score=78,
        verified_evidence_summary=(
            "Verified present-day evidence: Employer skills surveys consistently cite rising urgency for "
            "continuous upskilling across technical, analytical, and compliance functions."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2029 scenario: Rigid credential systems fail to recognize modular skills, "
            "locking capable mid-career workers out of evolving roles."
        ),
        uncertainty_and_limitations=(
            "Core foundational skills (critical thinking, systems reasoning, communication) remain durable "
            "even as specific software tools turn over quickly."
        ),
        evidence_and_references=[
            {
                "label": "Employer reskilling & talent-gap surveys",
                "source_type": "institutional_report",
                "summary": "Global workforce surveys report multi-year highs in expected core-skill disruption.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative credential-lag scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario tracking friction when hiring filters lag practical capability shifts.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Mid-career professionals in rapidly digitizing sectors",
            "Workers without employer-sponsored learning time",
            "Small businesses unable to afford continuous training",
        ],
        early_warning_indicators=[
            "Widening vacancy duration alongside simultaneous layoffs in the same sector",
            "Rapid turnover in required software toolsets within job descriptions",
        ],
        recommended_mitigation_steps=[
            "Shift hiring and promotion toward demonstrable skills and lifelong modular credentials.",
            "Allocate protected paid learning hours inside regular workweeks.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Focus 60% of learning on durable fundamentals (domain logic, verification, communication) and 40% on current tools.",
            ],
            "students": [
                "Learn how systems work under the hood rather than memorizing single-vendor interfaces.",
            ],
            "businesses": [
                "Provide paid upskilling time and skill-based internal mobility rather than external-only hiring.",
            ],
            "educational_institutions": [
                "Offer stackable micro-credentials and alumni refresher modules for rapidly changing fields.",
            ],
            "urban_communities": [
                "Partner public libraries and community colleges to provide free modular upskilling labs.",
            ],
        },
    ),
    _build_risk(
        id="fw-automation-inequality",
        title="Workplace Automation Inequality & Algorithmic Management",
        short_teaser="Productivity gains concentrating among capital owners while frontline workers face tighter surveillance.",
        description=(
            "Unequal access to AI productivity tools and invasive algorithmic productivity scoring can "
            "widen wage gaps, erode autonomy, and intensify burnout among monitored workers."
        ),
        category="future-of-work",
        emergence_year=2028,
        emergence_window="2027–2031",
        epistemic_stage="developing_trend",
        likelihood_score=73,
        impact_score=81,
        confidence_score=68,
        verified_evidence_summary=(
            "Verified present-day evidence: Labor studies document expanding use of automated scheduling, "
            "keystroke/attention monitoring, and algorithmic quota enforcement in logistics and remote support."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2031 scenario: Two-tier workplaces emerge where high-autonomy AI-augmented "
            "roles capture wage premiums while frontline roles face automated micromanagement."
        ),
        uncertainty_and_limitations=(
            "Labor protections, collective bargaining, and transparency mandates vary widely across jurisdictions."
        ),
        evidence_and_references=[
            {
                "label": "Algorithmic management & worker monitoring studies",
                "source_type": "institutional_report",
                "summary": "Documented stress and fairness concerns where automated metrics govern pay or discipline.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative two-tier productivity divergence",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario modeling uneven distribution of AI-driven margin expansion.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Warehouse, delivery, and gig-platform workers",
            "Call-center & remote operations staff",
            "Small firms lacking enterprise AI productivity suites",
        ],
        early_warning_indicators=[
            "Automated disciplinary triggers without human review",
            "Growing productivity-to-median-wage divergence inside AI-adopting firms",
        ],
        recommended_mitigation_steps=[
            "Guarantee human-in-the-loop review and worker visibility for any algorithmic evaluation tool.",
            "Share productivity gains via upskilling, shorter hours, or gain-sharing.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Understand workplace data-monitoring policies and document work outcomes independently.",
            ],
            "students": [
                "Study labor rights, human-centered system design, and algorithmic accountability.",
            ],
            "businesses": [
                "Ban opaque automated firing/discipline and audit productivity tools for bias and burnout.",
            ],
            "educational_institutions": [
                "Embed ethics and human-impact evaluation into management and engineering programs.",
            ],
            "urban_communities": [
                "Adopt municipal standards requiring transparency for algorithmic work-scheduling platforms.",
            ],
        },
    ),

    # =========================================================================
    # 4. HEALTHCARE
    # =========================================================================
    _build_risk(
        id="hc-medical-ai-reliability",
        title="Medical AI Reliability & Automation Bias",
        short_teaser="Model drift, out-of-distribution errors, and clinician over-trust leading to diagnostic harm.",
        description=(
            "Clinical decision-support and ambient scribing tools can hallucinate details, degrade when "
            "patient demographics shift, or induce clinicians to defer uncritically to automated suggestions."
        ),
        category="healthcare",
        emergence_year=2027,
        emergence_window="2026–2029",
        epistemic_stage="developing_trend",
        likelihood_score=76,
        impact_score=90,
        confidence_score=75,
        verified_evidence_summary=(
            "Verified present-day evidence: Peer-reviewed clinical evaluations show medical AI models can lose "
            "accuracy across hospitals/scanners, and generative scribes occasionally introduce fabricated clinical facts."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2030 scenario: Understaffed clinics deploy unvalidated consumer or ambient AI "
            "workflows without continuous post-market drift monitoring, compounding diagnostic blind spots."
        ),
        uncertainty_and_limitations=(
            "Rigorous prospective trials, regulatory post-market surveillance, and calibrated uncertainty UIs "
            "can significantly improve safety when enforced."
        ),
        evidence_and_references=[
            {
                "label": "Clinical dataset shift & ambient scribe evaluations",
                "source_type": "technical_benchmark",
                "summary": "Published evaluations highlight cross-site performance drops and transcription hallucination risks.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative under-monitored clinical rollout",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario modeling risks when staffing shortages drive unverified automation adoption.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Patients in under-resourced or high-volume clinics",
            "Underrepresented patient demographics in training data",
            "Overburdened primary-care clinicians",
        ],
        early_warning_indicators=[
            "Rising clinical note corrections or unnoticed copy-forward errors",
            "Absence of local validation metrics across age, sex, and device subgroups",
        ],
        recommended_mitigation_steps=[
            "Require local subgroup validation and continuous drift monitoring before clinical deployment.",
            "Design clinical UIs to surface uncertainty intervals and source evidence rather than single confident answers.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Review visit summaries in your patient portal for accuracy and treat consumer AI health chats as informational only.",
            ],
            "students": [
                "Health-sciences students should train on recognizing automation bias and verifying primary clinical signs.",
            ],
            "businesses": [
                "Health-tech vendors must publish subgroup error rates, calibration metrics, and post-deployment monitoring plans.",
            ],
            "educational_institutions": [
                "Medical and nursing schools should teach critical appraisal of clinical AI decision support.",
            ],
            "urban_communities": [
                "Support public health clinics with independent safety auditing for procured clinical tools.",
            ],
        },
    ),
    _build_risk(
        id="hc-data-privacy",
        title="Healthcare Data Privacy & Sensitive Inference Exposure",
        short_teaser="Fragmented wellness apps, AI scribes, and genetic datasets creating irreversible health privacy risks.",
        description=(
            "Health-related inferences increasingly flow outside traditional hospital privacy rules via wearables, "
            "mental-health chatbots, and third-party AI APIs, creating breach and discrimination hazards."
        ),
        category="healthcare",
        emergence_year=2026,
        emergence_window="2026–2029",
        epistemic_stage="existing_risk",
        likelihood_score=82,
        impact_score=85,
        confidence_score=79,
        verified_evidence_summary=(
            "Verified present-day evidence: Healthcare remains a top-targeted sector for ransomware and data theft, "
            "and regulators have cited consumer health apps for sharing sensitive telemetry with ad-tech trackers."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2030 scenario: Aggregated biometric, behavioral, and clinical datasets enable "
            "opaque health-risk profiling used in insurance pricing or employment screening."
        ),
        uncertainty_and_limitations=(
            "Stronger data-minimization laws, on-device health processing, and zero-retention enterprise AI "
            "agreements could substantially curb leakage."
        ),
        evidence_and_references=[
            {
                "label": "Healthcare breach & consumer health-app enforcement trends",
                "source_type": "observed_incident",
                "summary": "Documented breaches and regulatory actions involving non-HIPAA wellness/telehealth trackers.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative cross-source health profiling",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario exploring downstream harms of merged wearable and clinical leaks.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Patients using consumer telehealth & mental-health apps",
            "Hospital networks targeted by ransomware",
            "Individuals with chronic or genetic conditions",
        ],
        early_warning_indicators=[
            "Health apps lacking clear zero-data-sale commitments or local deletion controls",
            "Third-party AI vendors retaining patient audio/transcripts for model training",
        ],
        recommended_mitigation_steps=[
            "Enforce zero-retention, encrypted processing for any clinical AI vendor.",
            "Extend statutory health-privacy protections to wearables, wellness apps, and inferred health data.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Audit privacy settings on fitness/health apps and avoid pasting identifiable medical records into public AI tools.",
            ],
            "students": [
                "De-identify any health datasets used in academic projects and follow IRB data-governance rules.",
            ],
            "businesses": [
                "Sign strict Business Associate / zero-retention agreements and minimize telemetry collection.",
            ],
            "educational_institutions": [
                "Vetting campus counseling and student-health apps for strict non-commercial data boundaries.",
            ],
            "urban_communities": [
                "Advocate for municipal health-data protections covering community clinics and wellness programs.",
            ],
        },
    ),
    _build_risk(
        id="hc-unequal-ai-access",
        title="Unequal Access to AI-Enabled Healthcare",
        short_teaser="Advanced diagnostics and personalized medicine concentrating in affluent systems while rural care lags.",
        description=(
            "High licensing fees, compute demands, and specialist bottlenecks risk creating a two-tier health "
            "landscape where precision AI diagnostics benefit well-funded urban centers first."
        ),
        category="healthcare",
        emergence_year=2029,
        emergence_window="2028–2031",
        epistemic_stage="speculative_scenario",
        likelihood_score=71,
        impact_score=78,
        confidence_score=64,
        verified_evidence_summary=(
            "Verified present-day evidence: Adoption of advanced digital imaging, EHR-integrated AI tools, "
            "and specialist telehealth already skews heavily toward large academic and urban hospital networks."
        ),
        potential_future_scenario=(
            "Illustrative 2029–2031 scenario: Early-detection AI pipelines widen survival disparities unless "
            "public procurement and interoperable open standards lower barriers for rural and safety-net clinics."
        ),
        uncertainty_and_limitations=(
            "Open-weight medical tools and mobile-first triage systems could instead narrow access gaps if funded."
        ),
        evidence_and_references=[
            {
                "label": "Health-IT adoption disparities across hospital tiers",
                "source_type": "institutional_report",
                "summary": "Public health surveys show rural and safety-net facilities adopt advanced digital tools more slowly.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative 2030 diagnostic access gap",
                "source_type": "illustrative_synthesis",
                "summary": "Speculative scenario modeling diverging early-screening outcomes across funding tiers.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Rural & low-income communities",
            "Safety-net & community health clinics",
            "Global regions with limited specialist ratios",
        ],
        early_warning_indicators=[
            "Proprietary AI diagnostic add-ons priced outside public-insurance reimbursement",
            "Lack of multilingual or low-bandwidth clinical support options",
        ],
        recommended_mitigation_steps=[
            "Fund shared regional health-IT infrastructure and open, validated clinical tools.",
            "Reimburse equitable preventive screening workflows across safety-net providers.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Use community health centers and ask providers about covered preventive screenings.",
            ],
            "students": [
                "Build accessible, low-bandwidth, multilingual health-tech tools in civic hackathons and capstones.",
            ],
            "businesses": [
                "Offer tiered pricing and offline-capable builds for safety-net and rural clinics.",
            ],
            "educational_institutions": [
                "Partner academic medical centers with rural clinics for shared diagnostic capacity.",
            ],
            "urban_communities": [
                "Support mobile health clinics and public-library telehealth access booths.",
            ],
        },
    ),

    # =========================================================================
    # 5. EDUCATION
    # =========================================================================
    _build_risk(
        id="ed-ai-misinformation",
        title="AI-Generated Misinformation & Citation Fabrication",
        short_teaser="Confident-sounding synthetic inaccuracies and fabricated sources polluting study and public knowledge.",
        description=(
            "Students and educators using ungrounded generative tools encounter plausible-looking fake citations, "
            "historical distortions, and subtle scientific errors that compound when recycled online."
        ),
        category="education",
        emergence_year=2026,
        emergence_window="2026–2028",
        epistemic_stage="existing_risk",
        likelihood_score=88,
        impact_score=75,
        confidence_score=84,
        verified_evidence_summary=(
            "Verified present-day evidence: Benchmarks and academic integrity reviews repeatedly document "
            "non-existent citations and factual hallucinations in ungrounded LLM outputs."
        ),
        potential_future_scenario=(
            "Illustrative 2027–2029 scenario: SEO-optimized synthetic study sites flood search results, making "
            "primary-source verification harder for learners without structured media-literacy training."
        ),
        uncertainty_and_limitations=(
            "Retrieval-grounded tools with verifiable inline links are improving, though user habits often "
            "skip source clicking."
        ),
        evidence_and_references=[
            {
                "label": "Hallucinated citation & retrieval error studies",
                "source_type": "technical_benchmark",
                "summary": "Evaluations consistently show elevated fabrication rates when models answer without verified retrieval.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative synthetic-reference feedback loop",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario modeling web pollution as AI-generated articles cite earlier AI summaries.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "K–12 and university students",
            "Teachers & curriculum developers",
            "Self-directed adult learners",
        ],
        early_warning_indicators=[
            "Surge in student submissions citing non-existent papers or mismatched DOIs",
            "Proliferation of low-quality automated study-guide websites",
        ],
        recommended_mitigation_steps=[
            "Teach lateral reading and primary-source verification as core literacy from middle school onward.",
            "Require transparent citation chains linking claims directly to inspectable primary sources.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Always click through and verify primary sources before trusting or sharing AI summaries.",
            ],
            "students": [
                "Verify every quote, statistic, and citation against the original paper or textbook.",
            ],
            "businesses": [
                "Ground internal knowledge assistants strictly in verified company documents with clickable citations.",
            ],
            "educational_institutions": [
                "Grade source verification and reasoning process—not just polished final prose.",
            ],
            "urban_communities": [
                "Support public libraries as community hubs for media literacy and verified reference access.",
            ],
        },
    ),
    _build_risk(
        id="ed-automated-learning-overdependence",
        title="Overdependence on Automated Learning",
        short_teaser="Cognitive offloading eroding foundational writing, math reasoning, and productive struggle.",
        description=(
            "Instant AI homework completion can bypass the effortful mental practice needed to build durable "
            "problem-solving, critical reading, and independent synthesis skills."
        ),
        category="education",
        emergence_year=2027,
        emergence_window="2026–2030",
        epistemic_stage="developing_trend",
        likelihood_score=81,
        impact_score=77,
        confidence_score=73,
        verified_evidence_summary=(
            "Verified present-day evidence: Educator surveys and classroom pilots report widespread student use "
            "of generative tools for assignments alongside declining confidence in unassisted writing and coding tasks."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2030 scenario: Cohorts advance through secondary and tertiary education relying on "
            "AI scaffolding, struggling when placed in closed-book exams, labs, or novel real-world problem solving."
        ),
        uncertainty_and_limitations=(
            "Pedagogical redesign—such as Socratic tutoring modes, oral defenses, and staged drafting—can turn "
            "AI into a learning aid rather than a cognitive bypass."
        ),
        evidence_and_references=[
            {
                "label": "Classroom AI-usage & cognitive offloading research",
                "source_type": "institutional_report",
                "summary": "Early educational studies observe weaker retention when students skip independent problem attempts.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative skill-hollowing cohort scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario examining downstream assessment gaps if assignments remain purely take-home.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Secondary and university learners",
            "STEM & writing instructors",
            "Employers onboarding recent graduates",
        ],
        early_warning_indicators=[
            "Wide gap between take-home homework scores and in-class unassisted performance",
            "Unreliable AI-detector accusations creating distrust between teachers and students",
        ],
        recommended_mitigation_steps=[
            "Replace unreliable AI detectors with process-based assessments, oral walkthroughs, and in-person labs.",
            "Configure educational AI tools as Socratic hints rather than direct answer generators.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Attempt problems independently first before consulting AI hints, then test recall without tools.",
            ],
            "students": [
                "Use AI to quiz yourself or explain concepts you got stuck on—never to write your first draft.",
            ],
            "businesses": [
                "Use practical, interactive work samples and live problem discussions in graduate hiring.",
            ],
            "educational_institutions": [
                "Shift from take-home essay policing to staged drafting, studio critiques, and oral explanations.",
            ],
            "urban_communities": [
                "Fund after-school peer tutoring, robotics, and debate programs emphasizing human collaboration.",
            ],
        },
    ),
    _build_risk(
        id="ed-digital-inequality",
        title="Digital Education Inequality",
        short_teaser="High-end AI tutoring, broadband, and teacher training widening gaps between well-funded and underserved schools.",
        description=(
            "Unequal access to reliable devices, high-speed internet, quality localized AI tutors, and educator "
            "professional development risks compounding historic educational inequities."
        ),
        category="education",
        emergence_year=2028,
        emergence_window="2027–2031",
        epistemic_stage="developing_trend",
        likelihood_score=77,
        impact_score=80,
        confidence_score=76,
        verified_evidence_summary=(
            "Verified present-day evidence: Connectivity and device gaps persist across rural and low-income "
            "districts, and paid frontier AI subscriptions create uneven out-of-school learning advantages."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2031 scenario: Private-tier adaptive tutoring accelerates affluent learners while "
            "underfunded public schools struggle with outdated hardware and unmoderated free tools."
        ),
        uncertainty_and_limitations=(
            "Public digital infrastructure investments and open-access educational models could counteract this trend."
        ),
        evidence_and_references=[
            {
                "label": "School connectivity and digital-divide tracking",
                "source_type": "institutional_report",
                "summary": "Education equity reports document persistent home broadband and device disparities.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative tiered-tutoring divergence",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario modeling widening achievement gaps across subscription vs. unsupported tiers.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Low-income and rural students",
            "Underfunded public school districts",
            "Non-English-speaking learners underserved by English-first models",
        ],
        early_warning_indicators=[
            "AI curriculum pilots limited to affluent districts",
            "Homework platforms assuming high-bandwidth home connectivity or paid subscriptions",
        ],
        recommended_mitigation_steps=[
            "Provide public school districts with funded device lending, broadband access, and vetted open tools.",
            "Invest first in teacher training and multilingual curriculum adaptation.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Support local school tech-equity drives and library hotspot lending programs.",
            ],
            "students": [
                "Explore free open-educational resources (OER) and library digital-learning passes.",
            ],
            "businesses": [
                "Sponsor community school connectivity and donate refurbished enterprise laptops.",
            ],
            "educational_institutions": [
                "Ensure every required digital assignment works on school-loaned devices and low-bandwidth connections.",
            ],
            "urban_communities": [
                "Expand municipal Wi-Fi, neighborhood learning hubs, and free AI-literacy classes for parents.",
            ],
        },
    ),

    # =========================================================================
    # 6. SMART CITIES
    # =========================================================================
    _build_risk(
        id="sc-surveillance-privacy",
        title="Urban Surveillance & Biometric Privacy Erosion",
        short_teaser="Dense camera, license-plate, and IoT sensor meshes enabling persistent public tracking.",
        description=(
            "Interconnected street cameras, automated license-plate readers, Wi-Fi/BLE probes, and video analytics "
            "can turn routine civic movement into searchable behavioral histories without clear public consent."
        ),
        category="smart-cities",
        emergence_year=2027,
        emergence_window="2026–2030",
        epistemic_stage="existing_risk",
        likelihood_score=83,
        impact_score=82,
        confidence_score=78,
        verified_evidence_summary=(
            "Verified present-day evidence: Municipal deployments of automated license-plate readers, smart "
            "streetlight sensors, and third-party analytics have repeatedly sparked civil-liberties audits."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2030 scenario: Cross-agency data brokers fuse municipal sensor feeds with commercial "
            "location data, enabling warrantless pattern-of-life tracking."
        ),
        uncertainty_and_limitations=(
            "Municipal surveillance-ordinance laws, edge anonymization, and strict retention limits can preserve "
            "civic privacy while keeping useful traffic/safety telemetry."
        ),
        evidence_and_references=[
            {
                "label": "Municipal sensor & ALPR governance audits",
                "source_type": "institutional_report",
                "summary": "City oversight reports highlight gaps in vendor data-retention and sharing controls.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative sensor-fusion tracking scenario",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario examining privacy risks when disparate municipal and private feeds merge.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Urban residents & commuters",
            "Journalists, organizers, and vulnerable communities",
            "Municipal procurement & privacy officers",
        ],
        early_warning_indicators=[
            "Smart-city vendor contracts allowing secondary monetization or indefinite raw video storage",
            "Deployment of biometric analytics without public council hearings",
        ],
        recommended_mitigation_steps=[
            "Mandate public surveillance-impact assessments before deploying urban sensors.",
            "Process video at the edge (discarding raw frames) and prohibit third-party commercial data sharing.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Review phone location/Bluetooth permissions and attend local city-council tech oversight hearings.",
            ],
            "students": [
                "Engage in civic-tech audits and advocate for privacy-by-design in campus safety systems.",
            ],
            "businesses": [
                "Civic vendors should build edge-anonymization and short auto-deletion defaults into hardware.",
            ],
            "educational_institutions": [
                "Publish transparent campus camera and card-swipe retention policies.",
            ],
            "urban_communities": [
                "Pass municipal surveillance-oversight ordinances requiring annual public data audits.",
            ],
        },
    ),
    _build_risk(
        id="sc-critical-infra-vuln",
        title="Connected Critical Infrastructure Vulnerabilities",
        short_teaser="Centralized smart-grid, traffic, and water automation expanding cyber-physical attack surfaces.",
        description=(
            "Connecting traffic controllers, water treatment valves, EV charging networks, and building HVAC "
            "to cloud dashboards creates cascading disruption risks from software flaws or targeted intrusions."
        ),
        category="smart-cities",
        emergence_year=2029,
        emergence_window="2028–2031",
        epistemic_stage="speculative_scenario",
        likelihood_score=65,
        impact_score=93,
        confidence_score=62,
        verified_evidence_summary=(
            "Verified present-day evidence: Cybersecurity advisories have documented intrusions into internet-exposed "
            "water-utility programmable logic controllers (PLCs) and municipal OT networks."
        ),
        potential_future_scenario=(
            "Illustrative 2029–2031 scenario: Coordinated exploitation of a shared smart-city management platform "
            "simultaneously disrupts traffic signaling and EV load-balancing across a metro region."
        ),
        uncertainty_and_limitations=(
            "Air-gapped OT architectures, zero-trust industrial gateways, and mandatory security baselines can "
            "substantially contain blast radius."
        ),
        evidence_and_references=[
            {
                "label": "Operational technology (OT) utility advisories",
                "source_type": "observed_incident",
                "summary": "Public advisories warn against internet-exposed industrial controllers with default credentials.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative multi-system urban disruption",
                "source_type": "illustrative_synthesis",
                "summary": "Speculative scenario modeling shared-vendor supply-chain compromise across city subsystems.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Metro residents relying on transit, water, and power",
            "Municipal utility & emergency-management agencies",
            "Hospitals & logistics corridors",
        ],
        early_warning_indicators=[
            "Utility OT assets reachable from the public internet or sharing flat corporate Wi-Fi",
            "Smart-city procurement lacking software bill of materials (SBOM) or patch guarantees",
        ],
        recommended_mitigation_steps=[
            "Physically and logically isolate OT control networks from public internet and corporate IT.",
            "Require SBOMs, multi-factor access, and tested manual mechanical fallbacks in all city contracts.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Keep basic household emergency supplies and know non-digital neighborhood emergency resources.",
            ],
            "students": [
                "Train in OT/ICS security principles if studying cybersecurity or civil infrastructure.",
            ],
            "businesses": [
                "Build continuity plans for multi-hour transit, power, or municipal water disruptions.",
            ],
            "educational_institutions": [
                "Secure campus building-automation and energy systems on isolated network segments.",
            ],
            "urban_communities": [
                "Conduct annual cyber-physical tabletop exercises across transit, water, and emergency teams.",
            ],
        },
    ),
    _build_risk(
        id="sc-algorithmic-bias-urban",
        title="Algorithmic Bias in Urban & Public Services",
        short_teaser="Automated resource allocation, transit routing, and risk scoring reinforcing historic inequities.",
        description=(
            "When cities use historical incident logs or sensor density to allocate pothole repair, transit, "
            "inspections, or emergency resources, skewed baseline data can systematically underserve neighborhoods."
        ),
        category="smart-cities",
        emergence_year=2028,
        emergence_window="2027–2030",
        epistemic_stage="developing_trend",
        likelihood_score=75,
        impact_score=77,
        confidence_score=70,
        verified_evidence_summary=(
            "Verified present-day evidence: Civic audits of 311 service-request analytics and predictive "
            "allocation tools show reporting disparities often mirror smartphone and trust divides."
        ),
        potential_future_scenario=(
            "Illustrative 2028–2030 scenario: Automated municipal budgeting locks in feedback loops—routing fewer "
            "investments to neighborhoods with lower digital reporting rates."
        ),
        uncertainty_and_limitations=(
            "Participatory auditing, open algorithmic registries, and equity-weighted baseline sampling can "
            "prevent feedback loops when implemented proactively."
        ),
        evidence_and_references=[
            {
                "label": "Civic 311 & algorithmic-equity research",
                "source_type": "institutional_report",
                "summary": "Urban data studies show citizen-reporting datasets reflect socio-economic reporting skews.",
                "verified_present_day": True,
            },
            {
                "label": "Illustrative automated-budgeting feedback loop",
                "source_type": "illustrative_synthesis",
                "summary": "Demo scenario exploring compounding underinvestment from uncalibrated urban models.",
                "verified_present_day": False,
            },
        ],
        affected_population=[
            "Lower-income and digitally underserved neighborhoods",
            "Transit-dependent commuters",
            "City planners & civil rights advocates",
        ],
        early_warning_indicators=[
            "Opaque black-box vendor models determining municipal service prioritization",
            "Absence of neighborhood-level outcome disparity audits",
        ],
        recommended_mitigation_steps=[
            "Publish a public municipal algorithm registry detailing inputs, owners, and appeal channels.",
            "Combine digital telemetry with proactive field inspections and participatory community budgeting.",
        ],
        preparedness_by_audience={
            "individuals": [
                "Participate in local neighborhood boards and ask how city service priorities are calculated.",
            ],
            "students": [
                "Audit open city datasets in data-science courses to spot reporting bias.",
            ],
            "businesses": [
                "Civic AI vendors must provide explainable feature weights and disparity testing before contract award.",
            ],
            "educational_institutions": [
                "Partner urban-planning departments with local residents to co-design equitable civic metrics.",
            ],
            "urban_communities": [
                "Establish an independent civic algorithm registry and neighborhood equity review panel.",
            ],
        },
    ),
]


def get_all_risks() -> List[RiskItem]:
    """Return all illustrative risk items."""
    return RISKS_DATASET


def get_risk_by_id(risk_id: str) -> RiskItem | None:
    """Lookup a single risk by id."""
    for item in RISKS_DATASET:
        if item.id == risk_id:
            return item
    return None
