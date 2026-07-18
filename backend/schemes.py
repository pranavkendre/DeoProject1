"""
Government scheme matcher.
Returns relevant central + state schemes based on sector, capital, scale, and state.
Data sourced from: msme.gov.in, mudra.org.in, DPIIT, Invest India (July 2026)
"""

from typing import List, Dict, Any

# ── MUDRA tiers (PMMY) ────────────────────────────────────────────────────────
MUDRA_TIERS = [
    {
        "name": "MUDRA Shishu",
        "authority": "Ministry of Finance / PMMY",
        "max_loan": 50000,
        "description": "Collateral-free loans up to ₹50,000 for micro enterprises just starting out.",
        "eligibility": "Any non-farm micro business. No collateral required. No processing fee.",
        "apply_url": "https://www.mudra.org.in/",
        "tag": "Loan"
    },
    {
        "name": "MUDRA Kishore",
        "authority": "Ministry of Finance / PMMY",
        "max_loan": 500000,
        "description": "Collateral-free loans ₹50,000 – ₹5 Lakh for established micro enterprises.",
        "eligibility": "Existing micro business with 2+ years of operations. No collateral.",
        "apply_url": "https://www.mudra.org.in/",
        "tag": "Loan"
    },
    {
        "name": "MUDRA Tarun / Tarun Plus",
        "authority": "Ministry of Finance / PMMY",
        "max_loan": 2000000,
        "description": "Loans ₹5 Lakh – ₹20 Lakh for growing small enterprises. Budget 2024-25 enhanced ceiling to ₹20L.",
        "eligibility": "Small enterprises in manufacturing, trading, or services. Basic KYC required.",
        "apply_url": "https://www.mudra.org.in/",
        "tag": "Loan"
    },
]

# ── Central government schemes ─────────────────────────────────────────────────
CENTRAL_SCHEMES = [
    {
        "name": "PM FME – Formalization of Micro Food Enterprises",
        "authority": "Ministry of Food Processing Industries",
        "benefit": "35% capital subsidy up to ₹10 Lakh on eligible plant & machinery",
        "description": "Upgrades existing micro food processing units. Covers packaging, branding, and machinery upgrades.",
        "eligibility_sectors": ["food", "agri", "dairy", "spice", "pickle", "milling", "processing", "cashew", "apricot"],
        "eligibility_note": "Existing micro food processing unit with Udyam registration.",
        "apply_url": "https://pmfme.mofpi.gov.in/",
        "tag": "Subsidy"
    },
    {
        "name": "PMEGP – PM Employment Generation Programme",
        "authority": "Ministry of MSME / KVIC",
        "benefit": "15-35% capital subsidy. Max project cost ₹50L (manufacturing) / ₹20L (services)",
        "description": "For setting up new micro enterprises in manufacturing and service sectors. Subsidy varies by category (General: 15%, SC/ST/Women/NER: 25-35%).",
        "eligibility_sectors": ["all"],
        "eligibility_note": "New unit only. Applicant age 18+. For rural areas, education qualification Class VIII.",
        "apply_url": "https://www.kviconline.gov.in/pmegpeportal/",
        "tag": "Subsidy"
    },
    {
        "name": "CGTMSE – Credit Guarantee Fund",
        "authority": "Ministry of MSME / SIDBI",
        "benefit": "Collateral-free credit up to ₹5 Crore (enhanced from ₹2 Cr in Budget 2025)",
        "description": "Provides credit guarantee to banks lending to MSMEs without collateral. Reduces rejection risk.",
        "eligibility_sectors": ["all"],
        "eligibility_note": "Udyam-registered MSME. Loan through scheduled commercial bank or RRB.",
        "apply_url": "https://www.cgtmse.in/",
        "tag": "Guarantee"
    },
    {
        "name": "National Bamboo Mission",
        "authority": "Ministry of Agriculture",
        "benefit": "₹50,000 grant per artisan unit + 50% subsidy on tools and processing equipment",
        "description": "Promotes bamboo-based livelihood units. Covers planting, processing, and value-addition.",
        "eligibility_sectors": ["bamboo", "handicraft", "furniture", "craft"],
        "eligibility_note": "Individual/SHG in bamboo-rich districts. Udyam registration required.",
        "apply_url": "https://nbm.nic.in/",
        "tag": "Grant"
    },
    {
        "name": "PM Matsya Sampada Yojana",
        "authority": "Ministry of Fisheries",
        "benefit": "40% subsidy for fish processing units (60% for SC/ST/Women)",
        "description": "Funds cold storage, IQF facilities, fish feed units, and aquaculture infrastructure.",
        "eligibility_sectors": ["fish", "aquaculture", "fisheries", "seafood", "shrimp"],
        "eligibility_note": "Individual fishers, FPOs, SHGs, or processing companies.",
        "apply_url": "https://pmmsy.dof.gov.in/",
        "tag": "Subsidy"
    },
    {
        "name": "National Horticulture Mission (NHM)",
        "authority": "Ministry of Agriculture",
        "benefit": "50% subsidy on poly-house construction; 40% on cold storage",
        "description": "Supports floriculture, vegetable farming, fruit crops, and post-harvest infrastructure.",
        "eligibility_sectors": ["floriculture", "horticulture", "flower", "vegetable", "fruit", "apple"],
        "eligibility_note": "Individual farmers or agri-entrepreneurs with land ownership proof.",
        "apply_url": "https://nhb.gov.in/",
        "tag": "Subsidy"
    },
    {
        "name": "SFURTI – Cluster Development",
        "authority": "Ministry of MSME",
        "benefit": "Up to ₹3 Crore for setting up traditional industry clusters",
        "description": "Funds common facility centres, skill training, and marketing for artisan clusters (khadi, handicrafts, leather, jute).",
        "eligibility_sectors": ["handicraft", "leather", "jute", "silk", "weaving", "bamboo", "craft", "textile"],
        "eligibility_note": "Groups of 500+ artisans forming a cluster with a Implementing Agency.",
        "apply_url": "https://sfurti.msme.gov.in/",
        "tag": "Grant"
    },
    {
        "name": "ASIDE / MAI – Export Promotion",
        "authority": "Ministry of Commerce / APEDA / MPEDA",
        "benefit": "50% reimbursement on export certification costs; freight subsidy",
        "description": "APEDA supports agri-food exporters with certification, branding, and market development.",
        "eligibility_sectors": ["export", "agri", "spice", "food", "saffron", "cashew", "dairy", "fish", "organic"],
        "eligibility_note": "Udyam-registered unit with IEC (Import Export Code) from DGFT.",
        "apply_url": "https://apeda.gov.in/",
        "tag": "Export Support"
    },
]

# ── State-specific schemes ─────────────────────────────────────────────────────
STATE_SCHEMES: Dict[str, List[Dict]] = {
    "Tamil Nadu": [
        {
            "name": "TWEES – Tamil Nadu Women Entrepreneur Scheme",
            "benefit": "25% capital subsidy up to ₹10 Lakh for women-owned enterprises",
            "apply_url": "https://www.tiic.org/",
            "tag": "Subsidy"
        },
        {
            "name": "NEEDS – New Entrepreneur and Enterprise Development Scheme",
            "benefit": "25% back-end subsidy, max ₹75 Lakh via TIIC for projects up to ₹5 Cr",
            "apply_url": "https://www.tiic.org/",
            "tag": "Subsidy"
        }
    ],
    "Maharashtra": [
        {
            "name": "MAH-MSME Cluster Development",
            "benefit": "MIDC industrial plots at subsidised rates for MSME clusters",
            "apply_url": "https://www.midcindia.org/",
            "tag": "Infrastructure"
        }
    ],
    "Gujarat": [
        {
            "name": "Gujarat MSME Assistance Scheme",
            "benefit": "Interest subsidy of 7% for 5 years on term loans for new MSME units",
            "apply_url": "https://ic.gujarat.gov.in/",
            "tag": "Interest Subsidy"
        }
    ],
    "Karnataka": [
        {
            "name": "Karnataka Rajyotsava MSME Award Scheme",
            "benefit": "KSFC term loans at concessional rates + 5% interest subsidy for new units",
            "apply_url": "https://www.ksfc.in/",
            "tag": "Loan"
        }
    ],
    "Rajasthan": [
        {
            "name": "Rajasthan MSME Policy 2023",
            "benefit": "Investment subsidy 6-7% for 7 years; employment generation subsidy",
            "apply_url": "https://rajmsme.gov.in/",
            "tag": "Subsidy"
        }
    ],
    "Punjab": [
        {
            "name": "Punjab MSME Development Policy",
            "benefit": "5% interest subvention for 5 years; zero registration charges on MSME land",
            "apply_url": "https://punjabiindustries.gov.in/",
            "tag": "Interest Subsidy"
        }
    ],
    "Haryana": [
        {
            "name": "Haryana Enterprises Promotion Policy",
            "benefit": "Capital subsidy up to 20% of fixed capital investment; stamp duty exemption",
            "apply_url": "https://industries.haryana.gov.in/",
            "tag": "Subsidy"
        }
    ],
    "Uttarakhand": [
        {
            "name": "Uttarakhand Industrial Investment and Infrastructure Development Policy",
            "benefit": "100% stamp duty exemption; transport subsidy for mountain enterprises",
            "apply_url": "https://www.dicinvestuttarakhand.com/",
            "tag": "Subsidy"
        }
    ],
    "Himachal Pradesh": [
        {
            "name": "HP Industrial Policy 2019",
            "benefit": "Capital investment subsidy 15-30%; power tariff subsidy for 10 years",
            "apply_url": "https://himachalindustry.nic.in/",
            "tag": "Subsidy"
        }
    ],
    "Jammu & Kashmir": [
        {
            "name": "J&K New Central Sector Scheme for Industrial Development",
            "benefit": "Capital investment incentive 30% of investment; GST reimbursement for 10 years",
            "apply_url": "https://jakedi.com/",
            "tag": "Subsidy"
        }
    ],
    "West Bengal": [
        {
            "name": "West Bengal MSME Policy",
            "benefit": "25% capital subsidy up to ₹25L for new manufacturing units; power tariff rebate",
            "apply_url": "https://wbmsme.gov.in/",
            "tag": "Subsidy"
        }
    ],
    "Telangana": [
        {
            "name": "T-IDEA – Telangana Industrial Development and Entrepreneur Advancement",
            "benefit": "Investment subsidy 10-25% of fixed capital; plug-and-play TSIIC sheds available",
            "apply_url": "https://tsiic.telangana.gov.in/",
            "tag": "Subsidy"
        }
    ],
    "Kerala": [
        {
            "name": "Kerala MSME Development Policy",
            "benefit": "15% capital subsidy; KSIDC concessional loans; women entrepreneur priority",
            "apply_url": "https://www.ksidc.org/",
            "tag": "Subsidy"
        }
    ],
}


def get_matching_schemes(
    state: str,
    sector: str,
    user_capital: float,
    operational_scale: str
) -> List[Dict[str, Any]]:
    """Return relevant schemes for a given analysis context."""
    matched = []
    sector_lower = sector.lower()

    # MUDRA tier matching
    if user_capital <= 50000:
        matched.append({**MUDRA_TIERS[0], "relevance": "Your capital falls in the Shishu range."})
    elif user_capital <= 500000:
        matched.append({**MUDRA_TIERS[1], "relevance": "Your capital falls in the Kishore range — top-up financing available."})
    else:
        matched.append({**MUDRA_TIERS[2], "relevance": "Tarun loans can supplement your working capital needs."})

    # Central scheme matching
    for scheme in CENTRAL_SCHEMES:
        sectors = scheme["eligibility_sectors"]
        if "all" in sectors or any(kw in sector_lower for kw in sectors):
            matched.append({**scheme, "relevance": f"Applicable to {sector} enterprises."})

    # State-specific schemes
    state_list = STATE_SCHEMES.get(state, [])
    for s in state_list:
        matched.append({**s, "relevance": f"State-specific scheme for {state} enterprises.", "authority": f"{state} Government"})

    # Deduplicate by name
    seen = set()
    unique = []
    for s in matched:
        if s["name"] not in seen:
            seen.add(s["name"])
            unique.append(s)

    return unique[:8]  # Return top 8 most relevant
