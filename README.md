# AquaPulse AI

AquaPulse AI is a competition-ready demonstration platform for neighborhood-level urban water resilience planning. It connects clearly labeled demand, risk, anomaly, community-reporting, and future-scenario workflows.

> The current project is a transparent demonstration. It does not claim live municipal measurements or validated machine-learning accuracy.

## Run locally

### Backend
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Key behavior
- `/overview`: demonstration dashboard
- `/nearby`: geolocation, manual coordinates, radius selection, and external weather context
- `/forecast`: demand and stress scenarios
- `/simulator`: deterministic 2031 planning calculations
- `/reports`: persisted SQLite community reports
- `/assistant`: context-grounded assistant with a deterministic fallback

## Important limitations
- Neighborhood demand, supply, groundwater, and risk values are sample data.
- Open-Meteo weather and air-quality requests are live environmental context, not water measurements.
- Authentication is a demonstration login and does not provide production security.
- No trained forecasting model or longitudinal validation dataset is currently connected.

## Optional live assistant
The assistant uses deterministic answers by default. To enable provider-generated answers, create
`backend/.env` from `backend/.env.example`, then set `LLM_PROVIDER` to `openai`, `gemini`, or
`openai_compatible` and provide `LLM_API_KEY`. Set `LLM_MODEL` as needed; for an
OpenAI-compatible service, also set `LLM_BASE_URL`. Restart the backend after changing the
configuration. Provider errors fall back to the grounded demonstration-data assistant.

## Deploy
- Create the FastAPI service on Render from this repository using the included `render.yaml`.
  Set `CORS_ORIGINS` to the deployed frontend origin in the Render dashboard.
- Create a Vercel project from this repository with `frontend` as its root directory. Set
  `NEXT_PUBLIC_API_BASE_URL` to the Render service URL (without a trailing slash), then redeploy.
- The Render free service uses an ephemeral filesystem. SQLite-backed community reports and
  saved simulations are not durable across restarts or redeploys; use persistent storage or a
  managed database before relying on them.

See the documentation directory for the complete audit and implementation status.
