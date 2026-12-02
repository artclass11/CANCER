"""FastAPI entry point for the CANCER Research Atlas."""

from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from cancer_atlas import __version__
from cancer_atlas.sources import ResearchSourceError, search_pubmed, search_trials

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(
    title="CANCER Research Atlas",
    description=(
        "Open-source discovery of cancer literature and registered clinical trials. "
        "Research information only; not a medical decision-support device."
    ),
    version=__version__,
)


@app.get("/", include_in_schema=False)
async def home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/healthz", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "cancer-research-atlas", "version": __version__}


@app.get("/api/literature", tags=["research"])
async def literature(
    q: str = Query(default="cancer", min_length=2, max_length=200),
    limit: int = Query(default=20, ge=1, le=50),
) -> dict:
    try:
        items = await search_pubmed(q, limit)
    except ResearchSourceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {"source": "PubMed", "count": len(items), "items": items}


@app.get("/api/trials", tags=["research"])
async def trials(
    q: str = Query(default="cancer", min_length=2, max_length=200),
    limit: int = Query(default=20, ge=1, le=50),
) -> dict:
    try:
        items = await search_trials(q, limit)
    except ResearchSourceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {
        "source": "ClinicalTrials.gov",
        "count": len(items),
        "notice": "A study listing is not proof of efficacy or a decision about individual eligibility.",
        "items": items,
    }
