# SCI-INTEL — Scientific Microscopy Imaging Intelligence

**AI-based intelligent retrieval and quality-aware curation of scientific microscopy images**

A full-stack research platform for curating, retrieving and reviewing microscopy images, with acquisition-aware visual representations, quality-risk screening, and traceable human decisions.

This is an attributed, selectively sanitized portfolio snapshot of the **Research Team** project. The original repository is [Pranet20/AI-Based-Intelligent-Retrieval-of-Large-Scale-Scientific-Imaging-Data](https://github.com/Pranet20/AI-Based-Intelligent-Retrieval-of-Large-Scale-Scientific-Imaging-Data). Original software is MIT-licensed; see [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff). This snapshot is not an official replacement for the original project or research release.

## Problem and proposed solution

Scientific microscopy datasets are difficult to manage when image metadata is incomplete, acquisition conditions affect similarity, images are redundant, or image quality varies. SCI-INTEL combines image metadata, visual embeddings and computational quality signals with a human review workflow to help researchers find relevant images and make informed curation decisions.

## Features

- TIFF, PNG and JPEG ingestion, hashing and metadata extraction.
- DINOv2 ViT-S/14 embeddings and an acquisition-aware projection adapter.
- FAISS vector similarity retrieval, exact/near-duplicate and novelty screening.
- Focus, entropy, dynamic range and clipping-based quality signals, model-derived suspicious-region localization, and uncertainty-aware review.
- Comparable image evidence, structured explanations and parameter-targeted suggestions; not a substitute for specialist assessment.
- Curation workbench, image search, roles, provenance, audit and review decisions.

## Architecture

```mermaid
flowchart LR
  U[React workbench] --> API[FastAPI routes]
  API --> I[Image ingestion and metadata]
  I --> E[DINOv2 and acquisition adapter]
  E --> F[FAISS vector retrieval]
  I --> Q[Quality risk and duplicate screening]
  F --> R[Evidence and reviewer decisions]
  Q --> R
  API --> D[(SQLite or PostgreSQL)]
  R --> D
```

| Layer | Technologies |
| --- | --- |
| Web UI | React, TypeScript, React Router |
| API | Python 3.11, FastAPI, Uvicorn, Pydantic |
| ML & retrieval | PyTorch, DINOv2, FAISS, SciPy, NumPy, scikit-learn |
| Data | SQLAlchemy, SQLite / PostgreSQL, pandas, PyArrow, Pillow, TIFFFile |
| Security and provenance | JWT, role checks, SHA-256, database audit records |

## Local development

Install Python 3.11 and Node.js with npm. The app uses a fresh local SQLite database by default; PostgreSQL is supported through configuration.

```bash
git clone https://github.com/charandeep2107/sci-intel-microscopy.git
cd sci-intel-microscopy
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
npm --prefix project/frontend ci
python start.py
```

Open the user interface at http://127.0.0.1:3000 and the interactive API docs at http://127.0.0.1:8000/docs. The optional foundation model may require an initial download. Only import microscopy images you are authorized to use. Configure your own secret and database settings before any non-local deployment. The snapshot removes fixed development secrets and uses a generated local secret unless explicitly configured.

## Source layout

- `project/backend/app`: backend entrypoint, database, ML engines, security and services.
- `project/apis`: FastAPI routes.
- `project/frontend`: React workbench.
- `src`: reusable scientific imaging and research components.
- `project/tests`: application integration tests; some require external research fixtures.
- `configs`: research and pipeline configurations.

## Scope and limitations

The original team repository is the authoritative source for published research results, paper materials, reproduction scripts and data provenance. This source snapshot does **not** redistribute raw microscopy datasets, uploaded images, vector stores, databases, unpublished drafts, experimental output or archived releases. It includes one small original tracked adapter checkpoint required by the backend readiness probe; its SHA-256 matches the configuration. Dataset-dependent benchmarks and comparable evidence workflows require appropriate external licensed inputs. The sanitized snapshot has not been independently validated end-to-end. It is a research prototype, not a clinical or production service.

See the [dataset references](docs/reference/DATASETS.md), [rights notes](docs/reference/LICENSES.md), and [model card](docs/reference/MODEL_CARD.md).
