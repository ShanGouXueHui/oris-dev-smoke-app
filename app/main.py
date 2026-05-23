from fastapi import FastAPI


PROJECT_NAME = "oris-dev-smoke-app"
VERSION = "0.1.0"

app = FastAPI(title=PROJECT_NAME, version=VERSION)


@app.get("/health")
def health() -> dict[str, bool | str]:
    return {"ok": True, "service": PROJECT_NAME}


@app.get("/version")
def version() -> dict[str, str]:
    return {"name": PROJECT_NAME, "version": VERSION}
