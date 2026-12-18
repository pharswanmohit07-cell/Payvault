# PayVault

A prototype payment and expense-management interface with a FastAPI backend and a React frontend.

## Purpose and audience

PayVault is an educational full-stack prototype for developers reviewing API design, authentication flows, data models, and frontend/backend integration. Do not use it to process real payments or store real financial/customer data.

## Features

- FastAPI backend with authentication, wallet, transaction, contact, analytics, and admin routes.
- React frontend for the user-facing interface.
- SQLite as the default local database, with a configurable database URL.
- Optional synthetic demo accounts controlled by a server-side configuration flag.

The repository does not document a verified external payment-gateway integration. Treat payment-related UI and transaction records as a prototype unless a real provider integration is separately verified.

## Tech stack

- Python
- FastAPI and Uvicorn
- SQLAlchemy
- python-jose and passlib
- SQLite by default, with PostgreSQL URL adaptation in the backend
- React 18, Vite, and lucide-react

## Screenshots and demo

No dedicated application screenshot or verified public demo URL was found in the current repository tree. TODO: add a screenshot after confirming that it contains only synthetic demo data.

## Prerequisites

- Python
- pip
- Node.js and npm

## Install and run

### Backend

From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Set the environment variables described below before starting the backend:

```bash
uvicorn backend_main:app --reload --port 8000
```

The API documentation is available at `http://127.0.0.1:8000/docs` while the local server is running.

### Frontend

In a second terminal:

```bash
cd payvault-ui
npm install
npm run start
```

Build and preview the frontend with:

```bash
npm run build
npm run preview
```

## Environment variables

Use placeholder examples only. Configure actual values locally or in a secret manager.

| Name | Example |
| --- | --- |
| `SECRET_KEY` | `replace-with-random-signing-secret` |
| `ADMIN_KEY` | `replace-with-admin-secret` |
| `DATABASE_URL` | `sqlite:///./payvault.db` |
| `ENABLE_DEMO_ACCOUNTS` | `false` |

**Security note:** the current backend source still contains fallback values for the signing and admin keys. Do not deploy or publish this repository until those defaults are removed, strong secrets are configured, and any exposed historical credentials are rotated. Never use real financial or personal data in this prototype.

## Tests

No automated test command or test suite was identified in the current repository scan.

## Project status

Prototype / in progress. The frontend and API routes exist; production authentication, key management, payment-provider integration, and privacy controls require further review.

## License

An MIT License is proposed in the separate open [PR #2](https://github.com/pharswanmohit07-cell/Payvault/pull/2). It is not yet merged into the default branch.
