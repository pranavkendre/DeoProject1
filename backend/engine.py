from models import SectorBenchmark

def calculate_feasibility(user_input: dict, benchmark: SectorBenchmark) -> dict:
    # 1. Location Cost Adjustments (Tier-1 adds 20% cost, Tier-3 reduces by 20%)
    location_map = {
        "Tier-1": 1.2,
        "Tier-2": 1.0,
        "Tier-3": 0.8
    }
    loc_multiplier = location_map.get(user_input.get("location_tier"), 1.0)

    # 2. Scale Cost Adjustments (Micro reduces by 40%, Medium doubles it)
    scale_map = {
        "Micro": 0.6,
        "Small": 1.0,
        "Medium": 2.0
    }
    scale_multiplier = scale_map.get(user_input.get("operational_scale"), 1.0)

    # Calculate adjusted minimum capital requirement
    adjusted_min_cap = benchmark.min_capital_required * loc_multiplier * scale_multiplier
    user_cap = user_input["user_capital"]
    
    # Compare user capital against the adjusted capital minimum (Max 40 points)
    if user_cap >= adjusted_min_cap:
        capital_score = 40.0
    else:
        capital_score = (user_cap / adjusted_min_cap) * 40.0

    # Demand Score calculation (Max 30 points)
    demand_score = (benchmark.demand_score / 100.0) * 30.0

    # Base risk tolerance points (Max 30)
    risk_map = {
        "High": 30.0,
        "Medium": 25.0,
        "Low": 12.0  
    }
    base_risk_score = risk_map.get(user_input["user_risk_tolerance"], 20.0)
    
    # Distribution risk modifier (B2B wholesale is stable, D2C e-commerce is highly volatile)
    distribution_risk_map = {
        "B2B Wholesale": 5.0,
        "Local Retail": 0.0,
        "D2C E-commerce": -5.0
    }
    dist_modifier = distribution_risk_map.get(user_input.get("distribution_mode"), 0.0)

    # Total Risk Score (clamped between 0 and 30)
    risk_score = base_risk_score + dist_modifier
    risk_score = max(0.0, min(30.0, risk_score))
    
    # --- Deep Dive Business Diagnostics ---
    
    # A. Capital Adequacy
    gap_amount = user_cap - adjusted_min_cap
    if gap_amount >= 0:
        cap_status = "Surplus"
        cap_analysis = f"You have a capital surplus of ₹{int(gap_amount):,}. We recommend holding 15% of this surplus in a liquid reserve and allocating the rest directly to customer acquisition and inventory."
    else:
        cap_status = "Deficit"
        cap_analysis = f"You have a capital funding gap of ₹{int(abs(gap_amount)):,}. Consider securing micro-credit schemes (such as MUDRA loans), taking on a working partner, or starting at a smaller operational scale."

    # B. Strategic Mismatches and Warnings
    warnings = []
    location_tier = user_input.get("location_tier")
    scale = user_input.get("operational_scale")
    risk_tol = user_input.get("user_risk_tolerance")
    dist_mode = user_input.get("distribution_mode")

    if location_tier == "Tier-1" and scale == "Medium" and risk_tol == "Low":
        warnings.append("High Metro Overhead: Medium-scale operations in Tier-1 cities incur high commercial leases. This creates a high monthly breakeven target, which conflicts with your Low Risk tolerance profile.")
    
    if scale == "Micro" and dist_mode == "B2B Wholesale":
        warnings.append("Scale vs. Volume Mismatch: Micro-scale businesses often struggle to meet the supply volume and delivery SLA commitments required by B2B wholesale buyers. Consider Local Retail or D2C instead.")
        
    if risk_tol == "Low" and dist_mode == "D2C E-commerce":
        warnings.append("Channel Volatility Warning: D2C E-commerce is subject to high customer acquisition cost (CAC) volatility. Since your risk profile is Low, starting with local physical retail offers a more stable demand curve.")

    # C. Distribution Margin Adjustments
    margin_modifier = 0.0
    margin_note = "Standard industry margins."
    if dist_mode == "B2B Wholesale":
        margin_modifier = -5.0
        margin_note = "Margins adjusted lower by 5% due to wholesale discount tier, offset by high volume."
    elif dist_mode == "D2C E-commerce":
        margin_modifier = 5.0
        margin_note = "Margins adjusted higher by 5% due to direct consumer selling, subject to marketing cost offsets."

    adjusted_margin_min = max(0.0, benchmark.avg_margin_min + margin_modifier)
    adjusted_margin_max = max(0.0, benchmark.avg_margin_max + margin_modifier)
    
    # --- Final Aggregation ---
    final_score = int(capital_score + demand_score + risk_score)
    final_score = max(0, min(100, final_score))
    
    if final_score >= 80:
        verdict = "Strong Fit"
    elif final_score >= 50:
        verdict = "Conditional Fit"
    else:
        verdict = "Weak Fit"
        
    return {
        "feasibility_score": final_score,
        "verdict": verdict,
        "breakdown": {
            "capital_score_earned": round(capital_score, 1),
            "demand_score_earned": round(demand_score, 1),
            "risk_score_earned": round(risk_score, 1)
        },
        "financial_blueprint": {
            "expected_margin_range": f"{adjusted_margin_min}% - {adjusted_margin_max}%",
            "estimated_breakeven_months": benchmark.breakeven_months_estimate,
            "baseline_min_capital": benchmark.min_capital_required,
            "adjusted_min_capital": round(adjusted_min_cap, 2),
            "margin_notes": margin_note
        },
        "capital_adequacy": {
            "status": cap_status,
            "gap_amount": round(abs(gap_amount), 2),
            "analysis": cap_analysis
        },
        "strategic_fit_warnings": warnings,
        "market_insights": {
            "demand_analysis": benchmark.demand_analysis,
            "seasonality_patterns": benchmark.seasonality_patterns,
            "competitive_advantage_guide": benchmark.competitive_advantage_guide,
            "major_operational_risks": benchmark.major_operational_risks
        }
    }