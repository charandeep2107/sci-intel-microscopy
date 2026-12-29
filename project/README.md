# Application guide

| What you want to change | Where to start |
| --- | --- |
| A screen or shared control | [Pages](frontend/src/pages/), [components](frontend/src/components/) and [styles](frontend/src/styles/) |
| How the browser calls the server | [TypeScript HTTP client](frontend/src/api/client.ts) |
| An HTTP endpoint | [FastAPI routes](apis/) and [API reference](docs/API.md) |
| Startup, middleware or router registration | [Backend entry point](backend/app/main.py) |
| Business logic or image processing | [Services](backend/app/services/) and [ML engines](backend/app/ml/) |
| Database models, settings or permissions | [Database](backend/app/db/) and [core](backend/app/core/) |
| Integration tests or deployment | [Tests](tests/), [Dockerfiles](docker/) and [deployment guide](docs/DEPLOYMENT.md) |

## Follow a search request

The [search page](frontend/src/pages/Search.tsx) calls the [HTTP client](frontend/src/api/client.ts).
The [search routes](apis/search.py) handle the request and use the [FAISS engine](backend/app/ml/faiss_engine.py) to find similar images.
FastAPI serves all routes in the backend process.

## Run locally

Follow the [setup instructions](../README.md#52-local-development-environment-python-311--nodejs) first.
From the repository root, start both servers with one command.

```sh
python3 start.py
```

Press Ctrl+C once to stop both servers. On Windows use `python start.py`.

Open the [web app](http://localhost:3000) or [interactive API docs](http://127.0.0.1:8000/docs).
Run application tests from the repository root with `python -m pytest project/tests`.

The [research library](../src/) and [research tests](../tests/) live at the repository root.
The [release snapshot](../release_final/) preserves an earlier layout.

## Existing installations

The default storage directory moved from `platform/storage/` to `project/storage/`.
Check local environment overrides and stored file paths before using an existing database.
