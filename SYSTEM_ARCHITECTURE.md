# System Architecture

```text
Next.js frontend
  -> FastAPI routes
  -> SQLite persistence
  -> Public external weather/geocoding APIs

Deterministic intelligence
  -> explanations
  -> recommendations
  -> scenario results
```

The frontend uses Next.js App Router. The backend is FastAPI with Pydantic validation and SQLite community-report and simulation persistence. CORS is configurable through environment settings.
