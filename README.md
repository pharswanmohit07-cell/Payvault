# PayVault

PayVault is an educational payment-interface and expense-management prototype with a FastAPI backend and a React frontend. It is for learning and demonstration only; do not use it to process real payments or store real financial or customer data.

## Features in the current source

- FastAPI routes for account registration/login, user profile, wallet summaries, transactions, contacts, analytics, and admin operations.
- SQLAlchemy models with SQLite as the local default and a PostgreSQL connection option.
- A React 18 + Vite frontend.
- Preset demo accounts and bundled demo login credentials are not included.

The checked-in source does not establish a verified payment-provider integration. Treat payments and transaction records as prototype/demo functionality, not real money movement.

## Technology

- Python, FastAPI, Uvicorn, SQLAlchemy
- python-jose, passlib, python-dotenv
- SQLite by default; PostgreSQL via pg8000
- React 18, Vite, lucide-react

## Requirements

- Python 3.10+ (verify the version used by your hosting runtime)
- Node.js and npm

## Backend setup

From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Generate two different values with the command shown in that file and replace both placeholders. Each key must contain at least 32 characters. The backend refuses to start when either key is missing, empty, or too short. Never commit `.env`.

Required configuration:

- `SECRET_KEY` — JWT signing key; changing it invalidates existing login sessions.
- `ADMIN_KEY` — private key for administrative requests. Send it only in the `X-Admin-Key` HTTP header; it is not accepted in request bodies or query strings.

Optional configuration:

- `DATABASE_URL` — defaults to local SQLite; set this to your private hosted database URL in production.
- `ENABLE_DEMO_ACCOUNTS` — must remain `false`; preset demo accounts have been removed.

Start the API:

```bash
uvicorn backend_main:app --reload --port 8000
```

Local API documentation is available at `http://127.0.0.1:8000/docs`.

## Frontend setup

In a second terminal:

```bash
cd payvault-ui
npm install
npm run start
```

Create a production build with:

```bash
npm run build
npm run preview
```

## Screenshots and live demo

No verified screenshot or live-demo URL is documented in the current repository metadata or README. Add one after checking that it is online and contains only synthetic data.

## Security and project status

Prototype / in progress. The backend requires strong environment-provided signing and admin keys and has no fallback secrets. Historical credentials were committed in earlier Git revisions and must be treated as exposed: rotate both values before deploying this branch. Keep `ENABLE_DEMO_ACCOUNTS=false`.

Production hardening still requires review of authentication/session design, admin access controls, database permissions, payment-provider integration, privacy/data retention, CORS origins, and deployment configuration. Admin endpoints require the `X-Admin-Key` header and compare its value in constant time. Do not use real payment credentials or customer information in this learning project.

## License

The MIT license is proposed in [PR #2](https://github.com/pharswanmohit07-cell/Payvault/pull/2) and is not yet merged into the default branch.
