import time
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
from database import engine as db_engine, Base, get_db
import models, seed, schemas, engine
from schemes import get_matching_schemes

# ── Database initialisation with retry ────────────────────────────────────────
max_retries = 10
for attempt in range(max_retries):
    try:
        Base.metadata.create_all(bind=db_engine)
        seed.seed_initial_data()
        print("Database initialised and seeded.")
        break
    except OperationalError as e:
        if attempt == max_retries - 1:
            raise e
        print(f"DB connection attempt {attempt + 1} failed — retrying in 2s...")
        time.sleep(2)

# ── App setup ──────────────────────────────────────────────────────────────────
app = FastAPI(title="StepOne Analytics API", version="3.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Utility ───────────────────────────────────────────────────────────────────
def _get_benchmark_or_404(db: Session, state: str, sector: str):
    b = db.query(models.SectorBenchmark).filter_by(state=state, sector=sector).first()
    if not b:
        raise HTTPException(
            status_code=404,
            detail=f"No benchmark data for '{sector}' in '{state}'. Check /benchmarks for available combinations."
        )
    return b


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
def read_root():
    return {"status": "healthy", "version": "StepOne Analytics v3.0"}


@app.get("/benchmarks")
def get_all_benchmarks(db: Session = Depends(get_db)):
    """Return all state/sector combinations available in the database."""
    rows = db.query(
        models.SectorBenchmark.state,
        models.SectorBenchmark.sector,
        models.SectorBenchmark.competition_density,
        models.SectorBenchmark.sector_trend,
    ).all()
    return [
        {"state": r.state, "sector": r.sector,
         "competition_density": r.competition_density,
         "sector_trend": r.sector_trend}
        for r in rows
    ]


@app.post("/analyze")
def run_analysis(payload: schemas.AnalysisWizardInput, db: Session = Depends(get_db)):
    """Full feasibility analysis for a single scenario."""
    benchmark = _get_benchmark_or_404(db, payload.state, payload.sector)
    result = engine.calculate_feasibility(payload.model_dump(), benchmark)

    # Attach scheme recommendations
    result["recommended_schemes"] = get_matching_schemes(
        state=payload.state,
        sector=payload.sector,
        user_capital=payload.user_capital,
        operational_scale=payload.operational_scale,
    )

    # Attach city intelligence
    import json
    try:
        result["top_cities"] = json.loads(benchmark.top_cities) if benchmark.top_cities else []
    except Exception:
        result["top_cities"] = []

    # Attach sector metadata
    result["sector_meta"] = {
        "competition_density": benchmark.competition_density or "Moderate",
        "sector_trend": benchmark.sector_trend or "Stable",
    }

    return result


@app.post("/compare")
def compare_scenarios(payload: schemas.ComparatorInput, db: Session = Depends(get_db)):
    """Run up to 3 scenarios and return side-by-side results."""
    if len(payload.scenarios) < 2 or len(payload.scenarios) > 3:
        raise HTTPException(status_code=400, detail="Provide between 2 and 3 scenarios to compare.")

    import json
    results = []
    for scenario in payload.scenarios:
        benchmark = _get_benchmark_or_404(db, scenario.state, scenario.sector)
        analysis = engine.calculate_feasibility(scenario.model_dump(), benchmark)

        try:
            cities = json.loads(benchmark.top_cities) if benchmark.top_cities else []
        except Exception:
            cities = []

        results.append({
            "label": scenario.label,
            "state": scenario.state,
            "sector": scenario.sector,
            "feasibility_score": analysis["feasibility_score"],
            "verdict": analysis["verdict"],
            "breakdown": analysis["breakdown"],
            "financial_blueprint": analysis["financial_blueprint"],
            "capital_adequacy": analysis["capital_adequacy"],
            "strategic_fit_warnings": analysis["strategic_fit_warnings"],
            "sector_meta": {
                "competition_density": benchmark.competition_density or "Moderate",
                "sector_trend": benchmark.sector_trend or "Stable",
            },
            "top_cities": cities[:1],  # Best city in comparator
        })

    return {"scenarios": results}


@app.post("/benchmarks")
def create_benchmark(payload: schemas.SectorBenchmarkCreate, db: Session = Depends(get_db)):
    """Manually add a new sector benchmark."""
    if db.query(models.SectorBenchmark).filter_by(state=payload.state, sector=payload.sector).first():
        raise HTTPException(
            status_code=400,
            detail=f"Benchmark for {payload.sector} in {payload.state} already exists."
        )
    new_b = models.SectorBenchmark(**payload.model_dump())
    db.add(new_b)
    db.commit()
    db.refresh(new_b)
    return new_b
