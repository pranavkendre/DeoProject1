from sqlalchemy import Column, Integer, String, Float, Text
from database import Base

class SectorBenchmark(Base):
    __tablename__ = "sector_benchmarks"

    id = Column(Integer, primary_key=True, index=True)
    state = Column(String, index=True, nullable=False)
    sector = Column(String, index=True, nullable=False)

    # Core Mathematical Anchors
    demand_score = Column(Integer, default=50)
    avg_margin_min = Column(Float, nullable=False)
    avg_margin_max = Column(Float, nullable=False)
    min_capital_required = Column(Float, nullable=False)
    breakeven_months_estimate = Column(Integer, nullable=False)

    # Market Demand Details
    demand_analysis = Column(Text, nullable=True)
    seasonality_patterns = Column(Text, nullable=True)

    # Competitive Dynamics
    competition_density = Column(String(50), default="Moderate")  # Saturated, Moderate, Underserved
    competitive_advantage_guide = Column(Text, nullable=True)

    # Cost & Risk Structure
    fixed_cost_proportions = Column(Text, nullable=True)
    major_operational_risks = Column(Text, nullable=True)

    # New: Trend & City Intelligence
    sector_trend = Column(String(20), default="Stable")   # Rising, Stable, Declining
    top_cities = Column(Text, nullable=True)              # JSON string
