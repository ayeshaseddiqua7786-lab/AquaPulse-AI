# API Documentation

Run the interactive schema at `http://localhost:8000/docs`.

Representative endpoints:
- `GET /health`
- `GET /api/dashboard/overview`
- `GET /api/neighborhoods`
- `GET /api/nearby`
- `GET /api/location/environment`
- `GET /api/forecast/demand`
- `GET /api/forecast/water-stress`
- `POST /api/simulator/run`
- `POST /api/reports`
- `PATCH /api/reports/{id}/status`
- `POST /api/assistant/chat`

The assistant accepts `{"question":"...","history":[{"role":"user","content":"..."}]}`.
History is optional and limited to the most recent 12 user/assistant turns. Live model
responses require the optional provider configuration described in the README; otherwise
the endpoint returns a grounded deterministic fallback.

Requests and responses are demonstration-oriented unless a source endpoint explicitly returns external model context. Validation errors use HTTP 422.
