import json
from database import SessionLocal
from models import SectorBenchmark

# ── helpers ────────────────────────────────────────────────────────────────────
def c(*cities):
    """Encode top-city list as JSON string."""
    return json.dumps(cities)

# ── master dataset ──────────────────────────────────────────────────────────────
BENCHMARKS = []

# ── MADHYA PRADESH ─────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Madhya Pradesh", "sector": "Agri Food Processing",
        "demand_score": 85, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 500000.0, "breakeven_months_estimate": 14,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "High demand driven by robust grain and spice production in the central belt. Strong government subsidies support cold-chain logistics. PM FME scheme provides 35% capital subsidy for food processing units.",
        "seasonality_patterns": "Peak processing post-Rabi harvest (Apr-Jun) and Kharif harvest (Oct-Nov).",
        "competitive_advantage_guide": "Direct farmer tie-ups bypass middlemen; target export markets via MP Agro or APEDA-registered channels.",
        "major_operational_risks": "Crop failure risk from irregular monsoons; raw material price volatility.",
        "top_cities": c(
            {"city": "Indore", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Largest commercial hub, strong cold-chain infra"},
            {"city": "Bhopal", "infra_score": 75, "labor_cost": "Medium", "market_access": "High", "note": "State capital, good connectivity"},
            {"city": "Ujjain", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Agri belt proximity, lower overheads"}
        )
    },
    {
        "state": "Madhya Pradesh", "sector": "Organic Soybean Farming",
        "demand_score": 80, "avg_margin_min": 22.0, "avg_margin_max": 30.0,
        "min_capital_required": 200000.0, "breakeven_months_estimate": 10,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Surging global demand for certified organic soybean. MP is India's largest soybean producer. APEDA exports fetch 30% premium.",
        "seasonality_patterns": "Kharif crop: sowing Jun-Jul, harvest Oct-Nov.",
        "competitive_advantage_guide": "Obtain international organic certifications (NPOP/NOP) to access export premiums.",
        "major_operational_risks": "Soil audits required; cross-contamination from neighboring non-organic farms.",
        "top_cities": c(
            {"city": "Ujjain", "infra_score": 62, "labor_cost": "Low", "market_access": "Medium", "note": "Core soybean belt"},
            {"city": "Dewas", "infra_score": 58, "labor_cost": "Low", "market_access": "Medium", "note": "Strong agri processing cluster"},
            {"city": "Ratlam", "infra_score": 55, "labor_cost": "Low", "market_access": "Medium", "note": "Rail connectivity to ports"}
        )
    },
]

# ── UTTAR PRADESH ──────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Uttar Pradesh", "sector": "Dairy Farming",
        "demand_score": 90, "avg_margin_min": 15.0, "avg_margin_max": 22.0,
        "min_capital_required": 300000.0, "breakeven_months_estimate": 12,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "UP is India's largest milk-producing state (18% national output). Consistent daily demand in high-density urban corridors. Direct milk distribution has excellent penetration.",
        "seasonality_patterns": "Higher yield in winter flush season; slight drop in peak summer.",
        "competitive_advantage_guide": "Invest in automatic chilling units for Grade-A pricing; tie up with Mother Dairy or Amul procurement.",
        "major_operational_risks": "Fodder price inflation; cattle disease outbreaks (FMD); power cuts affect chilling.",
        "top_cities": c(
            {"city": "Lucknow", "infra_score": 78, "labor_cost": "Medium", "market_access": "High", "note": "Large urban demand base"},
            {"city": "Agra", "infra_score": 70, "labor_cost": "Medium", "market_access": "High", "note": "Dense population corridor"},
            {"city": "Mathura", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "Traditional dairy belt, low input costs"}
        )
    },
    {
        "state": "Uttar Pradesh", "sector": "Leather Handicrafts & Footwear",
        "demand_score": 78, "avg_margin_min": 18.0, "avg_margin_max": 25.0,
        "min_capital_required": 400000.0, "breakeven_months_estimate": 16,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Agra produces 65% of India's total leather footwear. Consistent export demand from EU and North America. MSME clusters in Kanpur and Agra supported by CLRI.",
        "seasonality_patterns": "Production slows in peak summer and monsoon humidity which affects leather drying.",
        "competitive_advantage_guide": "Vegetable tanning processes target eco-conscious luxury segments; GI tag for Agra footwear adds premium.",
        "major_operational_risks": "Stringent ETP (Effluent Treatment Plant) compliance; chemical safety regulations.",
        "top_cities": c(
            {"city": "Agra", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "National leather cluster, skilled labor pool"},
            {"city": "Kanpur", "infra_score": 68, "labor_cost": "Low", "market_access": "High", "note": "Established tannery belt"},
            {"city": "Noida", "infra_score": 85, "labor_cost": "Medium", "market_access": "High", "note": "Export logistics advantage"}
        )
    },
    {
        "state": "Uttar Pradesh", "sector": "Spice Processing & Packaging",
        "demand_score": 88, "avg_margin_min": 20.0, "avg_margin_max": 32.0,
        "min_capital_required": 250000.0, "breakeven_months_estimate": 10,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "UP is a major producer of chillies, turmeric, coriander. Packaged spice retail market growing at 9% CAGR. FSSAI-compliant units unlock modern trade and e-commerce channels.",
        "seasonality_patterns": "Post-harvest processing peaks in Mar-May; demand steady year-round.",
        "competitive_advantage_guide": "FSSAI certification + vacuum packing machines to extend shelf life and enter organised retail.",
        "major_operational_risks": "Adulteration scrutiny by FSSAI; raw material price spikes.",
        "top_cities": c(
            {"city": "Kannauj", "infra_score": 58, "labor_cost": "Low", "market_access": "Medium", "note": "Traditional spice belt, low setup cost"},
            {"city": "Lucknow", "infra_score": 78, "labor_cost": "Medium", "market_access": "High", "note": "Modern trade distribution hub"},
            {"city": "Varanasi", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "Heritage brand appeal for exports"}
        )
    },
]

# ── MAHARASHTRA ────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Maharashtra", "sector": "Food Processing & Packaged Foods",
        "demand_score": 92, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 700000.0, "breakeven_months_estimate": 14,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Maharashtra contributes 15.5% of India's industrial output. Mumbai-Pune corridor has a massive urban consumer base with high packaged food penetration. PM FME scheme covers 35% subsidy for upgradation.",
        "seasonality_patterns": "Demand peaks during Diwali and festive seasons (Sep-Nov); steady year-round for staples.",
        "competitive_advantage_guide": "Focus on health-forward categories (millets, superfoods) targeting urban premium consumers; tie up with D-Mart, BigBasket.",
        "major_operational_risks": "High Mumbai commercial real estate costs; strict FSSAI audits; competition from established FMCG brands.",
        "top_cities": c(
            {"city": "Pune", "infra_score": 88, "labor_cost": "High", "market_access": "High", "note": "Strong tech + consumer market, good logistics"},
            {"city": "Nashik", "infra_score": 72, "labor_cost": "Medium", "market_access": "High", "note": "Agri-processing hub, grape & wine belt"},
            {"city": "Aurangabad", "infra_score": 68, "labor_cost": "Low", "market_access": "Medium", "note": "AURIC industrial zone, lower costs"}
        )
    },
    {
        "state": "Maharashtra", "sector": "IT & SaaS Services",
        "demand_score": 95, "avg_margin_min": 25.0, "avg_margin_max": 45.0,
        "min_capital_required": 300000.0, "breakeven_months_estimate": 9,
        "competition_density": "Saturated", "sector_trend": "Rising",
        "demand_analysis": "Mumbai and Pune rank among India's top 5 tech hubs. Maharashtra hosts 41 SEZs. Growing demand for SaaS products from BFSI, healthcare, and retail sectors. Low capital requirement for services.",
        "seasonality_patterns": "Year-round demand. Project pipelines spike after Q4 (Jan-Mar) enterprise budget cycles.",
        "competitive_advantage_guide": "Target niche vertical SaaS (legal-tech, agri-tech, fintech) to avoid direct competition with large IT firms.",
        "major_operational_risks": "High Mumbai talent acquisition cost; client concentration risk; forex volatility for export-oriented units.",
        "top_cities": c(
            {"city": "Pune", "infra_score": 90, "labor_cost": "High", "market_access": "High", "note": "Top IT talent pool, established startup ecosystem"},
            {"city": "Mumbai", "infra_score": 95, "labor_cost": "Very High", "market_access": "Very High", "note": "BFSI and enterprise client access"},
            {"city": "Nashik", "infra_score": 70, "labor_cost": "Medium", "market_access": "Medium", "note": "Emerging IT hub with lower costs"}
        )
    },
    {
        "state": "Maharashtra", "sector": "Auto Components Manufacturing",
        "demand_score": 87, "avg_margin_min": 12.0, "avg_margin_max": 20.0,
        "min_capital_required": 1200000.0, "breakeven_months_estimate": 20,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Pune is India's auto manufacturing capital. Bajaj, Tata Motors, Volkswagen plants create deep MSME supply chains. ACMA (Auto Component Manufacturers Association) supports cluster development.",
        "seasonality_patterns": "Consistent demand. Short dip post-festival season due to OEM inventory adjustment.",
        "competitive_advantage_guide": "IATF 16949 certification is mandatory for Tier-1 supply; EV component retrofitting is emerging opportunity.",
        "major_operational_risks": "Steel and aluminum price volatility; EV disruption risk for ICE component makers.",
        "top_cities": c(
            {"city": "Pune", "infra_score": 90, "labor_cost": "High", "market_access": "High", "note": "Core auto hub, Bajaj/Tata proximity"},
            {"city": "Aurangabad", "infra_score": 72, "labor_cost": "Medium", "market_access": "High", "note": "Skoda/Bajaj plants nearby"},
            {"city": "Nashik", "infra_score": 70, "labor_cost": "Medium", "market_access": "Medium", "note": "Mahindra plant proximity"}
        )
    },
]

# ── TAMIL NADU ─────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Tamil Nadu", "sector": "Garments & Knitwear Export",
        "demand_score": 93, "avg_margin_min": 15.0, "avg_margin_max": 22.0,
        "min_capital_required": 600000.0, "breakeven_months_estimate": 14,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Tiruppur alone contributes 56% of India's knitwear exports (₹32,000 Cr annually). Tamil Nadu exports textiles worth $7.99 billion — largest among all states. TWEES scheme gives 25% capital subsidy to women entrepreneurs.",
        "seasonality_patterns": "Export orders peak Oct-Feb for Western winter season; slower Apr-Jun.",
        "competitive_advantage_guide": "OEKO-TEX and GOTS certifications open EU sustainable fashion markets with 20-30% price premiums.",
        "major_operational_risks": "Water-intensive dyeing units face TNPCB compliance costs; worker retention in lean seasons.",
        "top_cities": c(
            {"city": "Tiruppur", "infra_score": 85, "labor_cost": "Medium", "market_access": "Very High", "note": "Knitwear capital, deep buyer network"},
            {"city": "Coimbatore", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Spinning mills cluster, machinery access"},
            {"city": "Chennai", "infra_score": 90, "labor_cost": "High", "market_access": "Very High", "note": "Port access for exports, large market"}
        )
    },
    {
        "state": "Tamil Nadu", "sector": "Auto Ancillary & Engineering",
        "demand_score": 88, "avg_margin_min": 14.0, "avg_margin_max": 20.0,
        "min_capital_required": 900000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Chennai is India's 'Detroit'. Ford (legacy), Hyundai, TVS, Ashok Leyland create massive Tier-2/3 MSME supply chains. TN has 51 SEZs. TIDCO and SIPCOT estates offer plug-and-play industrial sheds.",
        "seasonality_patterns": "Stable year-round. Minor dips during factory shutdowns (Pongal week, Diwali).",
        "competitive_advantage_guide": "Invest in CNC machining precision to qualify for EV drivetrain component contracts.",
        "major_operational_risks": "Chennai flooding risk for ground-floor units; rising skilled machinist wages.",
        "top_cities": c(
            {"city": "Chennai", "infra_score": 92, "labor_cost": "High", "market_access": "Very High", "note": "Hyundai/TVS OEM proximity"},
            {"city": "Hosur", "infra_score": 80, "labor_cost": "Medium", "market_access": "High", "note": "Tata Electronics EV hub, growing demand"},
            {"city": "Coimbatore", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Pump & motor MSME cluster"}
        )
    },
    {
        "state": "Tamil Nadu", "sector": "Leather Goods & Accessories",
        "demand_score": 82, "avg_margin_min": 20.0, "avg_margin_max": 30.0,
        "min_capital_required": 450000.0, "breakeven_months_estimate": 15,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Chennai-Vellore belt hosts India's largest leather tannery cluster. CLRI (Central Leather Research Institute) in Chennai provides free technical support. Bags, wallets, belts in high export demand.",
        "seasonality_patterns": "Export orders steady. Domestic retail spikes during Diwali and wedding season.",
        "competitive_advantage_guide": "Laser-cut designs and ERP-integrated quality control to access luxury brand sub-contracting.",
        "major_operational_risks": "ETP compliance mandatory; ban on chrome tanning without treatment plants.",
        "top_cities": c(
            {"city": "Vellore", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Ambur leather cluster, skilled artisans"},
            {"city": "Chennai", "infra_score": 90, "labor_cost": "High", "market_access": "Very High", "note": "CLRI access, export logistics"},
            {"city": "Ranipet", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "SIIDCO tannery zone, lower compliance cost"}
        )
    },
]

# ── GUJARAT ────────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Gujarat", "sector": "Chemicals & Pharmaceuticals",
        "demand_score": 90, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 1500000.0, "breakeven_months_estimate": 22,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Gujarat accounts for ~35% of India's chemical production. Ankleshwar and Vapi are Asia's largest chemical industrial estates. DPIIT ranked Gujarat #1 startup state for 5 consecutive years.",
        "seasonality_patterns": "Year-round industrial demand. Export orders peak Q1 (Apr-Jun) post global inventory cycles.",
        "competitive_advantage_guide": "Backward integration into API (Active Pharmaceutical Ingredients) manufacturing unlocks 3x margins vs bulk chemicals.",
        "major_operational_risks": "Strict GPCB (Gujarat Pollution Control Board) compliance; high utility tariff in GIDC estates.",
        "top_cities": c(
            {"city": "Surat", "infra_score": 88, "labor_cost": "Medium", "market_access": "High", "note": "Petrochemical and textile chemical hub"},
            {"city": "Ankleshwar", "infra_score": 80, "labor_cost": "Medium", "market_access": "High", "note": "Dedicated chemical estate, plug-and-play"},
            {"city": "Ahmedabad", "infra_score": 90, "labor_cost": "Medium", "market_access": "Very High", "note": "Financial and logistics center"}
        )
    },
    {
        "state": "Gujarat", "sector": "Diamond Processing & Jewellery",
        "demand_score": 88, "avg_margin_min": 8.0, "avg_margin_max": 15.0,
        "min_capital_required": 800000.0, "breakeven_months_estimate": 18,
        "competition_density": "Saturated", "sector_trend": "Stable",
        "demand_analysis": "Surat processes 90% of the world's cut and polished diamonds. India's gems and jewellery sector is $39.3 billion. Skilled workforce of 1 million diamond artisans in Surat alone.",
        "seasonality_patterns": "Sales peak during Diwali and wedding season (Oct-Mar). Export orders steady throughout year.",
        "competitive_advantage_guide": "Lab-grown diamond processing is a high-growth niche with lower raw material risk than natural diamonds.",
        "major_operational_risks": "High working capital tied to inventory; global diamond market price volatility; forex exposure.",
        "top_cities": c(
            {"city": "Surat", "infra_score": 92, "labor_cost": "Medium", "market_access": "Very High", "note": "World's diamond processing capital"},
            {"city": "Ahmedabad", "infra_score": 90, "labor_cost": "Medium", "market_access": "High", "note": "Gold jewellery retail market"},
            {"city": "Rajkot", "infra_score": 75, "labor_cost": "Low", "market_access": "Medium", "note": "Emerging jewellery manufacturing"}
        )
    },
    {
        "state": "Gujarat", "sector": "Ceramic & Sanitary Ware",
        "demand_score": 85, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 1000000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Morbi (Gujarat) produces 70% of India's ceramic tiles. ₹40,000 Cr annual turnover. Real estate boom driving 8% sector growth. Exports to 150+ countries.",
        "seasonality_patterns": "Demand tracks real estate construction cycles — peaks Oct-Feb and May-Jun.",
        "competitive_advantage_guide": "Digital printing technology enables premium tile designs with 40% better margins vs plain tiles.",
        "major_operational_risks": "High natural gas dependency for kilns; rising energy costs; over-supply in standard tile segments.",
        "top_cities": c(
            {"city": "Morbi", "infra_score": 80, "labor_cost": "Low", "market_access": "High", "note": "Ceramic capital, cheapest raw materials"},
            {"city": "Rajkot", "infra_score": 76, "labor_cost": "Low", "market_access": "High", "note": "Sanitary ware cluster"},
            {"city": "Ahmedabad", "infra_score": 90, "labor_cost": "Medium", "market_access": "Very High", "note": "Dealer network and logistics hub"}
        )
    },
]

# ── KARNATAKA ──────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Karnataka", "sector": "IT & Software Services",
        "demand_score": 96, "avg_margin_min": 28.0, "avg_margin_max": 50.0,
        "min_capital_required": 250000.0, "breakeven_months_estimate": 8,
        "competition_density": "Saturated", "sector_trend": "Rising",
        "demand_analysis": "Bengaluru hosts 400+ MNCs and 10,000+ tech startups. Karnataka's GSDP grew 65% in 4 years. NASSCOM reports 1.6 million tech professionals in Bengaluru. Abundant angel and VC funding.",
        "seasonality_patterns": "Year-round demand. Hiring peaks in Jan-Mar and Jul-Aug post appraisal cycles.",
        "competitive_advantage_guide": "AI/ML, cybersecurity, and DevOps services command 2x billing rates vs generalist IT.",
        "major_operational_risks": "Extreme talent competition; high attrition rates (22%+); Bengaluru infrastructure bottlenecks.",
        "top_cities": c(
            {"city": "Bengaluru", "infra_score": 94, "labor_cost": "Very High", "market_access": "Very High", "note": "Silicon Valley of India, unmatched ecosystem"},
            {"city": "Mysuru", "infra_score": 74, "labor_cost": "Medium", "market_access": "Medium", "note": "Emerging IT satellite city, 40% lower costs"},
            {"city": "Hubli-Dharwad", "infra_score": 68, "labor_cost": "Low", "market_access": "Medium", "note": "NASSCOM approved IT SEZ"}
        )
    },
    {
        "state": "Karnataka", "sector": "Silk Weaving & Textiles",
        "demand_score": 82, "avg_margin_min": 22.0, "avg_margin_max": 38.0,
        "min_capital_required": 350000.0, "breakeven_months_estimate": 14,
        "competition_density": "Underserved", "sector_trend": "Stable",
        "demand_analysis": "Karnataka produces 70% of India's raw silk. Mysuru silk GI tag commands premium pricing globally. Government Silk Directorate provides subsidised yarn to weavers.",
        "seasonality_patterns": "Wedding season (Oct-Feb) drives peak saree demand. Silk yarn availability constrained in Jul-Aug.",
        "competitive_advantage_guide": "Combine traditional Mysuru silk with contemporary designs; target export through craft fair platforms.",
        "major_operational_risks": "Silk cocoon price fluctuations; competition from cheaper Chinese silk imports.",
        "top_cities": c(
            {"city": "Mysuru", "infra_score": 75, "labor_cost": "Low", "market_access": "High", "note": "GI-tagged silk hub, gov support"},
            {"city": "Ramanagara", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Cocoon market hub, raw silk access"},
            {"city": "Bengaluru", "infra_score": 94, "labor_cost": "High", "market_access": "Very High", "note": "Designer retail and export market"}
        )
    },
    {
        "state": "Karnataka", "sector": "Floriculture & Horticulture",
        "demand_score": 84, "avg_margin_min": 25.0, "avg_margin_max": 40.0,
        "min_capital_required": 300000.0, "breakeven_months_estimate": 12,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Karnataka exports cut flowers worth ₹1,200 Cr annually. Bengaluru's climate is ideal for rose, gerbera, and carnation cultivation. National Horticulture Mission provides 50% subsidy on poly-house construction.",
        "seasonality_patterns": "Valentine's Day (Feb) and wedding season drive price peaks. Export orders steady for European markets.",
        "competitive_advantage_guide": "Dutch auction certification unlocks European wholesale markets; cold-van logistics to Bengaluru airport is critical.",
        "major_operational_risks": "Post-harvest losses without cold chain; plant disease outbreaks can wipe out entire batches.",
        "top_cities": c(
            {"city": "Bengaluru Rural", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Airport proximity, ideal climate"},
            {"city": "Kolar", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Established rose growing belt"},
            {"city": "Chikkaballapur", "infra_score": 58, "labor_cost": "Low", "market_access": "Medium", "note": "NHB subsidised poly-house zone"}
        )
    },
]

# ── TELANGANA ──────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Telangana", "sector": "Pharmaceutical Manufacturing",
        "demand_score": 91, "avg_margin_min": 20.0, "avg_margin_max": 32.0,
        "min_capital_required": 2000000.0, "breakeven_months_estimate": 24,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Hyderabad is the 'Pharma Capital of India', contributing 35% of bulk drugs and 30% of formulations. Genome Valley hosts 200+ biotech/pharma firms. T-Hub provides startup support.",
        "seasonality_patterns": "Year-round demand for APIs and generics. Export orders peak Jan-Mar for US/EU generics tenders.",
        "competitive_advantage_guide": "US FDA and EU GMP certifications unlock high-margin export contracts worth 5x domestic pricing.",
        "major_operational_risks": "High compliance costs for WHO-GMP; API raw material sourcing dependency on China.",
        "top_cities": c(
            {"city": "Hyderabad", "infra_score": 92, "labor_cost": "High", "market_access": "Very High", "note": "Pharma Valley, 200+ companies nearby"},
            {"city": "Sangareddy", "infra_score": 72, "labor_cost": "Medium", "market_access": "High", "note": "TSIIC pharma estate with plug-and-play"},
            {"city": "Vikarabad", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Lower land cost, emerging pharma zone"}
        )
    },
    {
        "state": "Telangana", "sector": "Warehousing & Logistics",
        "demand_score": 88, "avg_margin_min": 14.0, "avg_margin_max": 22.0,
        "min_capital_required": 1000000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Hyderabad is a logistics gateway between north and south India. E-commerce boom driving 3PL warehouse demand. Rajiv Gandhi International Airport (10th busiest in India) boosts air cargo.",
        "seasonality_patterns": "Peak demand during festive season (Sep-Nov) for e-commerce fulfilment. Year-round for FMCG.",
        "competitive_advantage_guide": "Bonded warehouses near RGIA airport fetch premium rents from pharma cold-chain and electronics clients.",
        "major_operational_risks": "Fire safety compliance costs; high land acquisition cost in ORR belt.",
        "top_cities": c(
            {"city": "Hyderabad", "infra_score": 92, "labor_cost": "High", "market_access": "Very High", "note": "Hub location, RGIA access"},
            {"city": "Shamshabad", "infra_score": 80, "labor_cost": "Medium", "market_access": "High", "note": "Airport proximity, logistics SEZ"},
            {"city": "Patancheru", "infra_score": 72, "labor_cost": "Medium", "market_access": "High", "note": "NH-65 connectivity, lower lease rates"}
        )
    },
]

# ── KERALA ─────────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "Kerala", "sector": "Ayurveda & Wellness Products",
        "demand_score": 89, "avg_margin_min": 28.0, "avg_margin_max": 45.0,
        "min_capital_required": 400000.0, "breakeven_months_estimate": 14,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "Kerala is the global epicentre of authentic Ayurveda. Wellness tourism generates ₹10,000+ Cr annually. International demand for Kerala Ayurvedic oils and herbal products growing 15% CAGR.",
        "seasonality_patterns": "Tourist season (Nov-Mar) drives wellness retreat revenue; product exports steady year-round.",
        "competitive_advantage_guide": "ISO 22000 and GMP certification enables export to EU wellness markets; D2C brand on Amazon Global is viable.",
        "major_operational_risks": "Adulteration claims damage brand trust; strict Drugs & Cosmetics Act compliance for Ayurvedic claims.",
        "top_cities": c(
            {"city": "Thrissur", "infra_score": 75, "labor_cost": "Medium", "market_access": "High", "note": "Ayurveda herb procurement belt"},
            {"city": "Thiruvananthapuram", "infra_score": 78, "labor_cost": "Medium", "market_access": "High", "note": "State capital, wellness tourism hub"},
            {"city": "Kottayam", "infra_score": 70, "labor_cost": "Low", "market_access": "Medium", "note": "Medicinal plant availability, lower costs"}
        )
    },
    {
        "state": "Kerala", "sector": "Cashew Processing & Export",
        "demand_score": 86, "avg_margin_min": 15.0, "avg_margin_max": 25.0,
        "min_capital_required": 600000.0, "breakeven_months_estimate": 16,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Kerala processes 50% of India's cashew exports. Kollam is the 'Cashew Capital of the World'. Women SHG units are highly productive. APEDA supports export certification.",
        "seasonality_patterns": "Raw cashew procurement peaks Feb-May. Export orders peak Oct-Jan for holiday gifting markets.",
        "competitive_advantage_guide": "Value-added flavoured and coated cashews command 60% higher margins than plain exports.",
        "major_operational_risks": "Raw cashew import tariff fluctuations; high deshelling labor cost vs automated competition from Vietnam.",
        "top_cities": c(
            {"city": "Kollam", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Global cashew processing hub"},
            {"city": "Kochi", "infra_score": 85, "labor_cost": "High", "market_access": "Very High", "note": "Port access for exports"},
            {"city": "Quilandy", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Lower competition, traditional cluster"}
        )
    },
]

# ── WEST BENGAL ────────────────────────────────────────────────────────────────
BENCHMARKS += [
    {
        "state": "West Bengal", "sector": "Jute Products & Handicrafts",
        "demand_score": 78, "avg_margin_min": 20.0, "avg_margin_max": 35.0,
        "min_capital_required": 200000.0, "breakeven_months_estimate": 10,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "India produces 75% of world's jute. Global demand for eco-friendly jute bags surged after plastic bag bans. Government mandatory packaging orders provide stable floor demand.",
        "seasonality_patterns": "Jute harvest Jul-Sep; processing and export orders peak Oct-Feb.",
        "competitive_advantage_guide": "Fashion-forward jute accessories (bags, rugs, home décor) fetch 3x premium over bulk commodity jute.",
        "major_operational_risks": "Fluctuating jute MSP; competition from synthetic substitutes; limited premium brand recognition.",
        "top_cities": c(
            {"city": "Kolkata", "infra_score": 80, "labor_cost": "Low", "market_access": "High", "note": "Jute board HQ, export logistics"},
            {"city": "Barasat", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Jute mill belt, cheap labor"},
            {"city": "Howrah", "infra_score": 65, "labor_cost": "Low", "market_access": "High", "note": "Industrial cluster, skilled weavers"}
        )
    },
    {
        "state": "West Bengal", "sector": "Fish Processing & Aquaculture",
        "demand_score": 87, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 400000.0, "breakeven_months_estimate": 12,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "West Bengal is India's largest fish-producing state. Shrimp and hilsa exports to Bangladesh, Middle East growing. PM Matsya Sampada Yojana provides 40% subsidy for fish processing units.",
        "seasonality_patterns": "Peak hilsa season Aug-Oct; year-round for aquaculture shrimp.",
        "competitive_advantage_guide": "IQF (Individual Quick Freezing) facility + HACCP certification enables EU/US export with 40% higher realization.",
        "major_operational_risks": "Cold chain dependency; cyclone risk for coastal units; disease outbreaks in shrimp farms.",
        "top_cities": c(
            {"city": "Kolkata", "infra_score": 80, "labor_cost": "Low", "market_access": "High", "note": "Port logistics, MPEDA office"},
            {"city": "Haldia", "infra_score": 70, "labor_cost": "Low", "market_access": "High", "note": "Port proximity, industrial estate"},
            {"city": "Diamond Harbour", "infra_score": 55, "labor_cost": "Low", "market_access": "Medium", "note": "Coastal belt, low land cost"}
        )
    },
]

# ── EXISTING STATES (RAJASTHAN, DELHI NCR, HARYANA, PUNJAB, UTTARAKHAND, HP, J&K, LADAKH, CG) ──
BENCHMARKS += [
    {
        "state": "Rajasthan", "sector": "Stone & Marble Processing",
        "demand_score": 80, "avg_margin_min": 20.0, "avg_margin_max": 30.0,
        "min_capital_required": 800000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Rajasthan produces 90% of India's marble and sandstone. Sustained real estate demand for premium Rajasthani stone. Kishangarh is the world's largest marble trading hub.",
        "seasonality_patterns": "Reduced excavation during monsoon (Jul-Sep) due to quarry flooding.",
        "competitive_advantage_guide": "Slab polishing machinery captures higher-margin value-add; countertop and premium flooring segments.",
        "major_operational_risks": "High power consumption; strict mining department compliance; waste disposal costs.",
        "top_cities": c(
            {"city": "Kishangarh", "infra_score": 78, "labor_cost": "Low", "market_access": "High", "note": "World's largest marble market"},
            {"city": "Jodhpur", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Sandstone belt, handicraft export"},
            {"city": "Jaipur", "infra_score": 80, "labor_cost": "Medium", "market_access": "High", "note": "Retail and export hub"}
        )
    },
    {
        "state": "Rajasthan", "sector": "Heritage Tourism Homestays",
        "demand_score": 85, "avg_margin_min": 25.0, "avg_margin_max": 40.0,
        "min_capital_required": 600000.0, "breakeven_months_estimate": 20,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Rajasthan receives 5 crore+ tourists annually. International footfall recovering post-COVID. Airbnb listings growing 35% YoY. Authentic heritage experience commands premium room rates.",
        "seasonality_patterns": "High season Oct-Mar; steep drop in summer (Apr-Jun) due to extreme heat.",
        "competitive_advantage_guide": "Curate experiential packages (camel safaris, folk dance, organic Rajasthani meals) to increase revenue per guest.",
        "major_operational_risks": "High dependence on tourism trends; seasonal cash flow management.",
        "top_cities": c(
            {"city": "Jaipur", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Pink City, highest tourist volume"},
            {"city": "Jaisalmer", "infra_score": 60, "labor_cost": "Low", "market_access": "High", "note": "Desert fort tourism, unique experience"},
            {"city": "Udaipur", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Lake City, luxury segment demand"}
        )
    },
    {
        "state": "Rajasthan", "sector": "Handicrafts & Block Printing",
        "demand_score": 83, "avg_margin_min": 30.0, "avg_margin_max": 50.0,
        "min_capital_required": 150000.0, "breakeven_months_estimate": 8,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Jaipur block printing, blue pottery, and Bandhani textiles are globally recognised. D2C craft platforms (Jaypore, Craftsvilla, Etsy India) enable direct international selling with 40-60% margins.",
        "seasonality_patterns": "Export orders peak Oct-Jan for Western holiday season; domestic wedding season Oct-Feb.",
        "competitive_advantage_guide": "GI registration + Etsy/Amazon Handmade store unlocks premium export pricing; storytelling brand building essential.",
        "major_operational_risks": "Natural dye inconsistency; artisan availability during festival season; imitation products dilute brand.",
        "top_cities": c(
            {"city": "Jaipur", "infra_score": 80, "labor_cost": "Low", "market_access": "Very High", "note": "Craft capital, export buyer network"},
            {"city": "Sanganer", "infra_score": 60, "labor_cost": "Low", "market_access": "High", "note": "Block printing cluster"},
            {"city": "Barmer", "infra_score": 45, "labor_cost": "Very Low", "market_access": "Medium", "note": "Traditional embroidery belt"}
        )
    },
    {
        "state": "Delhi NCR", "sector": "E-commerce Logistics",
        "demand_score": 95, "avg_margin_min": 12.0, "avg_margin_max": 18.0,
        "min_capital_required": 600000.0, "breakeven_months_estimate": 15,
        "competition_density": "Moderate", "sector_trend": "Rising",
        "demand_analysis": "NCR is India's largest e-commerce delivery zone. Quick-commerce players (Blinkit, Zepto) expanding dark store networks. 8 million+ daily deliveries in NCR region.",
        "seasonality_patterns": "Huge spike during festive sales (Oct-Nov). Steady year-round for grocery and pharma.",
        "competitive_advantage_guide": "EV delivery fleet reduces fuel cost by 60% and aligns with corporate green mandates from Flipkart/Amazon.",
        "major_operational_risks": "High delivery partner churn; traffic congestion affecting SLAs; rising fuel costs.",
        "top_cities": c(
            {"city": "Gurugram", "infra_score": 90, "labor_cost": "High", "market_access": "Very High", "note": "Corporate client base, tech integration"},
            {"city": "Noida", "infra_score": 85, "labor_cost": "Medium", "market_access": "Very High", "note": "E-commerce warehouse belt, NH-58"},
            {"city": "Faridabad", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "Lower land cost, industrial connectivity"}
        )
    },
    {
        "state": "Delhi NCR", "sector": "Co-Working Space Operators",
        "demand_score": 87, "avg_margin_min": 20.0, "avg_margin_max": 30.0,
        "min_capital_required": 1500000.0, "breakeven_months_estimate": 24,
        "competition_density": "Saturated", "sector_trend": "Stable",
        "demand_analysis": "NCR has 15 million+ office workers. Hybrid work trend creates sustained demand for flex seats. WeWork, IndiQube, Awfis IPO validates the market. Enterprise contracts providing stable revenue.",
        "seasonality_patterns": "Consistent year-round demand; minor lease churn in April at financial year end.",
        "competitive_advantage_guide": "Focus on premium enterprise memberships with high-speed internet, power backup, and event networking space.",
        "major_operational_risks": "High fixed commercial rental liabilities; vacancy rate risk during economic downturns.",
        "top_cities": c(
            {"city": "Gurugram", "infra_score": 92, "labor_cost": "Very High", "market_access": "Very High", "note": "MNC belt, premium demand"},
            {"city": "Noida", "infra_score": 85, "labor_cost": "High", "market_access": "High", "note": "IT park belt, startup ecosystem"},
            {"city": "New Delhi", "infra_score": 88, "labor_cost": "High", "market_access": "Very High", "note": "Central location, government client access"}
        )
    },
    {
        "state": "Delhi NCR", "sector": "EdTech & Coaching Centres",
        "demand_score": 93, "avg_margin_min": 30.0, "avg_margin_max": 55.0,
        "min_capital_required": 300000.0, "breakeven_months_estimate": 10,
        "competition_density": "Saturated", "sector_trend": "Stable",
        "demand_analysis": "Delhi NCR is India's coaching industry capital — Kota feeder market, UPSC, CAT, JEE preparation. Online-offline hybrid model growing post-COVID. 40 million+ students in NCR catchment.",
        "seasonality_patterns": "Enrolment peaks Apr-Jun (academic year start) and Nov-Dec (competitive exam season).",
        "competitive_advantage_guide": "Niche specialization (IELTS, cybersecurity, data science) yields 3x ARPU over generic JEE coaching.",
        "major_operational_risks": "Digital competition from free YouTube channels; instructor dependency risk.",
        "top_cities": c(
            {"city": "New Delhi", "infra_score": 88, "labor_cost": "High", "market_access": "Very High", "note": "UPSC/civil services demand hub"},
            {"city": "Noida", "infra_score": 85, "labor_cost": "Medium", "market_access": "High", "note": "IT upskilling demand"},
            {"city": "Gurugram", "infra_score": 90, "labor_cost": "High", "market_access": "High", "note": "Corporate training market"}
        )
    },
    {
        "state": "Haryana", "sector": "Agri-Tech Services",
        "demand_score": 88, "avg_margin_min": 18.0, "avg_margin_max": 26.0,
        "min_capital_required": 450000.0, "breakeven_months_estimate": 14,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Haryana farmers are tech-progressive with 85%+ smartphone penetration. Drone spraying, soil testing APIs, and weather-based advisory services in high demand from cooperative unions.",
        "seasonality_patterns": "Year-round demand with spikes during sowing seasons (Jun-Jul and Nov-Dec).",
        "competitive_advantage_guide": "Form partnerships with local FPOs for bulk subscriptions; government DARE-funded pilot projects available.",
        "major_operational_risks": "Slow internet connectivity in remote pockets; farmer trust acquisition barriers.",
        "top_cities": c(
            {"city": "Gurugram", "infra_score": 90, "labor_cost": "High", "market_access": "High", "note": "Tech talent and VC access"},
            {"city": "Karnal", "infra_score": 65, "labor_cost": "Low", "market_access": "High", "note": "Agri research hub, NDRI campus nearby"},
            {"city": "Hisar", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "Cotton and wheat belt, field deployment"}
        )
    },
    {
        "state": "Haryana", "sector": "Automobile Component Machining",
        "demand_score": 84, "avg_margin_min": 12.0, "avg_margin_max": 18.0,
        "min_capital_required": 1000000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Manesar-Gurugram belt hosts Maruti Suzuki, Hero MotoCorp, and 2,000+ MSME component suppliers. IMT Manesar is one of Asia's densest auto-industrial zones.",
        "seasonality_patterns": "Consistent demand with short shutdowns during major festivals (Diwali, Holi).",
        "competitive_advantage_guide": "IATF 16949 + ISO 14001 dual certification to qualify for Tier-1 supplier and attract MNC contracts.",
        "major_operational_risks": "Steel/aluminium price escalation; client concentration on single OEM contract.",
        "top_cities": c(
            {"city": "Manesar", "infra_score": 88, "labor_cost": "Medium", "market_access": "Very High", "note": "Maruti/Hero proximity, IMT estate"},
            {"city": "Faridabad", "infra_score": 78, "labor_cost": "Medium", "market_access": "High", "note": "Engineering MSME cluster"},
            {"city": "Sonipat", "infra_score": 68, "labor_cost": "Low", "market_access": "Medium", "note": "Lower land cost, Kundli estate"}
        )
    },
    {
        "state": "Punjab", "sector": "Wheat & Paddy Milling",
        "demand_score": 92, "avg_margin_min": 10.0, "avg_margin_max": 15.0,
        "min_capital_required": 1200000.0, "breakeven_months_estimate": 18,
        "competition_density": "Moderate", "sector_trend": "Stable",
        "demand_analysis": "Punjab is India's breadbasket — contributes 25% of national wheat and 20% of rice to central pool. Mandi network is the most robust in India. Government procurement ensures demand floor.",
        "seasonality_patterns": "Peak milling post Rabi (Apr-May) and Kharif (Oct-Nov) harvests.",
        "competitive_advantage_guide": "Direct linkages with farmer groups improves grain quality grading; rice bran oil extraction is a high-margin byproduct.",
        "major_operational_risks": "MSP regulation dependency; high electricity tariffs for shellers; water table depletion concerns.",
        "top_cities": c(
            {"city": "Ludhiana", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Industrial hub, milling equipment access"},
            {"city": "Amritsar", "infra_score": 75, "labor_cost": "Low", "market_access": "High", "note": "Grain mandi proximity"},
            {"city": "Bathinda", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "Grain belt heartland"}
        )
    },
    {
        "state": "Punjab", "sector": "Sports Goods Manufacturing",
        "demand_score": 85, "avg_margin_min": 18.0, "avg_margin_max": 28.0,
        "min_capital_required": 500000.0, "breakeven_months_estimate": 14,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Jalandhar produces 75% of India's sports goods and 20% of world's inflatable balls. Suppliers to FIFA World Cup, IPL, and Olympic equipment. DPIIT sports goods cluster scheme available.",
        "seasonality_patterns": "Export orders peak Jun-Sep for European/American sports seasons. Domestic cricket goods peak Mar-May.",
        "competitive_advantage_guide": "ISI/CE marking on equipment enables institutional bulk orders from schools and sports federations.",
        "major_operational_risks": "Cheap Chinese imports undercutting on price; rubber and synthetic leather material price spikes.",
        "top_cities": c(
            {"city": "Jalandhar", "infra_score": 78, "labor_cost": "Low", "market_access": "High", "note": "World sports goods hub, skilled workforce"},
            {"city": "Ludhiana", "infra_score": 82, "labor_cost": "Medium", "market_access": "High", "note": "Industrial raw material access"},
            {"city": "Phagwara", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "Lower overhead, growing cluster"}
        )
    },
    {
        "state": "Uttarakhand", "sector": "Eco-Tourism & Wellness Retreats",
        "demand_score": 88, "avg_margin_min": 25.0, "avg_margin_max": 40.0,
        "min_capital_required": 800000.0, "breakeven_months_estimate": 22,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Uttarakhand receives 3.5 crore tourists annually. Post-COVID wellness travel demand surged 40%. Rishikesh yoga tourism attracts 300,000+ international visitors per year.",
        "seasonality_patterns": "Peak Apr-Jun and Dec-Jan; monsoon (Jul-Sep) sees low footfall.",
        "competitive_advantage_guide": "Curated organic farm-to-table dining and yoga workshops command premium pricing; digital nomad packages growing.",
        "major_operational_risks": "Landslides and flash floods; strict eco-sensitive zone regulations.",
        "top_cities": c(
            {"city": "Rishikesh", "infra_score": 70, "labor_cost": "Low", "market_access": "Very High", "note": "Yoga capital, international tourist pull"},
            {"city": "Mussoorie", "infra_score": 65, "labor_cost": "Low", "market_access": "High", "note": "Hill station premium, honeymoon market"},
            {"city": "Dehradun", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "State capital, year-round demand"}
        )
    },
    {
        "state": "Himachal Pradesh", "sector": "Apple Cold Storage & Logistics",
        "demand_score": 85, "avg_margin_min": 18.0, "avg_margin_max": 30.0,
        "min_capital_required": 1500000.0, "breakeven_months_estimate": 24,
        "competition_density": "Underserved", "sector_trend": "Stable",
        "demand_analysis": "HP produces 90% of India's apples. Controlled Atmosphere (CA) cold storage can triple farm-gate apple prices. Post-harvest loss currently 30%+ without CA storage.",
        "seasonality_patterns": "Peak inflow Aug-Oct; gradual off-loading until Apr.",
        "competitive_advantage_guide": "Smart IoT-based temperature tracking + grading service for smallholders on commission model.",
        "major_operational_risks": "Power outages can destroy inventory; high capital lock-in for refrigeration; road closures in winter.",
        "top_cities": c(
            {"city": "Shimla", "infra_score": 68, "labor_cost": "Low", "market_access": "High", "note": "Largest apple belt, state HQ"},
            {"city": "Kullu", "infra_score": 60, "labor_cost": "Low", "market_access": "Medium", "note": "High-altitude apple production"},
            {"city": "Solan", "infra_score": 65, "labor_cost": "Low", "market_access": "Medium", "note": "Highway connectivity to Delhi markets"}
        )
    },
    {
        "state": "Jammu & Kashmir", "sector": "Saffron & Dry Fruit Processing",
        "demand_score": 90, "avg_margin_min": 20.0, "avg_margin_max": 35.0,
        "min_capital_required": 350000.0, "breakeven_months_estimate": 12,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Kashmiri saffron (GI tagged) fetches ₹2.5-3 lakh per kg wholesale. Walnut and almond exports growing 20% YoY via e-commerce. NAFED and JKEDI provide marketing support.",
        "seasonality_patterns": "Saffron harvest Oct-Nov; dry fruit sales peak Nov-Jan festive season.",
        "competitive_advantage_guide": "GI tag authentication + premium branded packaging unlocks UAE, US expat premium market at 2x prices.",
        "major_operational_risks": "Geopolitical instability causing logistics delays; climate change reducing saffron yields.",
        "top_cities": c(
            {"city": "Srinagar", "infra_score": 65, "labor_cost": "Low", "market_access": "High", "note": "State hub, airport connectivity"},
            {"city": "Pampore", "infra_score": 50, "labor_cost": "Very Low", "market_access": "Medium", "note": "Saffron heartland, GI zone"},
            {"city": "Sopore", "infra_score": 52, "labor_cost": "Low", "market_access": "Medium", "note": "Dry fruit mandi, bulk trade"}
        )
    },
    {
        "state": "Ladakh", "sector": "Apricot Processing & Oil Extraction",
        "demand_score": 82, "avg_margin_min": 22.0, "avg_margin_max": 38.0,
        "min_capital_required": 250000.0, "breakeven_months_estimate": 14,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "Ladakhi sweet apricot kernel oil fetches ₹8,000-12,000/litre in natural cosmetics market. D2C brands successfully positioning Ladakhi apricot as premium ingredient. LAHDC provides processing subsidies.",
        "seasonality_patterns": "Harvest Jul-Aug; processing before winter passes close. Limited 4-month operational window.",
        "competitive_advantage_guide": "Solar-powered cold-press extraction maintains maximum nutrient quality for cosmetics-grade oil.",
        "major_operational_risks": "Winter isolation drives up logistics costs; very short harvest window; altitude challenges for machinery.",
        "top_cities": c(
            {"city": "Leh", "infra_score": 55, "labor_cost": "Low", "market_access": "Medium", "note": "Administrative center, airport logistics"},
            {"city": "Nubra Valley", "infra_score": 40, "labor_cost": "Very Low", "market_access": "Low", "note": "Apricot heartland, lowest costs"},
            {"city": "Kargil", "infra_score": 45, "labor_cost": "Very Low", "market_access": "Low", "note": "Secondary production zone"}
        )
    },
    {
        "state": "Chhattisgarh", "sector": "Bamboo Crafts & Furniture",
        "demand_score": 78, "avg_margin_min": 25.0, "avg_margin_max": 45.0,
        "min_capital_required": 150000.0, "breakeven_months_estimate": 8,
        "competition_density": "Underserved", "sector_trend": "Rising",
        "demand_analysis": "CG has 15 lakh hectares of bamboo forest. Urban eco-furniture demand growing 20% CAGR. NHB (National Bamboo Mission) provides ₹50,000 grant per artisan unit.",
        "seasonality_patterns": "Demand steady year-round; production slows during monsoon (Jun-Aug) when forest access restricted.",
        "competitive_advantage_guide": "Modern minimalistic designs + e-commerce D2C bypass middlemen; Instagram marketing effective for artisan products.",
        "major_operational_risks": "Forest department clearances for bamboo transit; moisture damage without proper treatment.",
        "top_cities": c(
            {"city": "Raipur", "infra_score": 72, "labor_cost": "Low", "market_access": "High", "note": "State capital, commercial hub"},
            {"city": "Bastar", "infra_score": 45, "labor_cost": "Very Low", "market_access": "Medium", "note": "Traditional bamboo craft belt"},
            {"city": "Jagdalpur", "infra_score": 50, "labor_cost": "Low", "market_access": "Medium", "note": "Tribal craft clusters, NHB support"}
        )
    },
]


# ── SEED FUNCTION ───────────────────────────────────────────────────────────────
def seed_initial_data():
    db = SessionLocal()
    try:
        seeded, skipped = 0, 0
        for data in BENCHMARKS:
            exists = db.query(SectorBenchmark).filter_by(
                state=data["state"],
                sector=data["sector"]
            ).first()
            if not exists:
                db.add(SectorBenchmark(**data))
                print(f"  + Seeded: {data['state']} — {data['sector']}")
                seeded += 1
            else:
                skipped += 1
        db.commit()
        print(f"Seeding complete: {seeded} added, {skipped} already existed.")
    except Exception as e:
        db.rollback()
        print(f"Seeding error: {e}")
        raise
    finally:
        db.close()
