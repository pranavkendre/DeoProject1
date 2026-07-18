from typing import Optional, List
from pydantic import BaseModel

class SectorBenchmarkCreate(BaseModel):
    state: str
    sector: str
    demand_score: int
    avg_margin_min: float
    avg_margin_max: float
    min_capital_required: float
    breakeven_months_estimate: int
    demand_analysis: Optional[str] = None
    seasonality_patterns: Optional[str] = None
    competition_density: Optional[str] = "Moderate"
    competitive_advantage_guide: Optional[str] = None
    fixed_cost_proportions: Optional[str] = None
    major_operational_risks: Optional[str] = None
    sector_trend: Optional[str] = "Stable"
    top_cities: Optional[str] = None  # JSON string of city data

class AnalysisWizardInput(BaseModel):
    state: str
    sector: str
    user_capital: float
    user_risk_tolerance: str  # "Low", "Medium", "High"
    location_tier: str        # "Tier-1", "Tier-2", "Tier-3"
    operational_scale: str    # "Micro", "Small", "Medium"
    distribution_mode: str    # "Local Retail", "B2B Wholesale", "D2C E-commerce"

class ScenarioInput(BaseModel):
    label: str
    state: str
    sector: str
    user_capital: float
    user_risk_tolerance: str
    location_tier: str
    operational_scale: str
    distribution_mode: str

class ComparatorInput(BaseModel):
    scenarios: List[ScenarioInput]

class Config:
    from_attributes = True
