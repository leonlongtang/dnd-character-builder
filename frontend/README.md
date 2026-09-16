# D&D Character Builder — Frontend

React + TypeScript + Vite + Tailwind. Talks to the FastAPI backend for D&D reference data and (later) characters and campaigns.

## Docker

From the `frontend/` directory:

```bash
# Build and run (production build served by nginx)
docker compose up --build

# Or run in background
docker compose up -d
```

App: **http://localhost:5173**

To point the app at a specific API URL in the image, build with an arg:

```bash
docker compose build --build-arg VITE_API_URL=http://localhost:8000
docker compose up -d
```

(If you don’t set `VITE_API_URL`, the built app uses relative URLs; use a reverse proxy or ensure backend is on the same origin.)

## Local development

### Setup

```bash
npm install
```

Copy `.env.example` to `.env` if you need to point at a specific API URL (optional in dev; see below).

### Run

```bash
npm run dev
```

Opens at `http://localhost:5173`. In development, Vite proxies `/dnd`, `/users`, `/campaigns`, `/characters`, and `/health` to `http://localhost:8000`, so start the backend in another terminal:

```bash
cd ../backend
uvicorn app.main:app --reload
```

### Build

```bash
npm run build
npm run preview   # preview production build
```

For production, set `VITE_API_URL` to your backend URL before building.
