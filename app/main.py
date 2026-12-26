"""A deliberately small API, so the pipeline around it stays the focus."""

import os

from fastapi import FastAPI

app = FastAPI(title="release-info", docs_url=None, redoc_url=None)


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/version")
def version() -> dict[str, str]:
    return {"commit": os.environ.get("GIT_COMMIT", "unknown")}
