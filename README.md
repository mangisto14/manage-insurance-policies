# Insurance AI Agent — ניהול פוליסות ביטוח

מערכת AI לניהול פוליסות ביטוח בעברית.

## הפעלה מקומית

```bash
cp .env.example .env
# ערוך .env והכנס את ה-OPENAI_API_KEY שלך

cd infrastructure
docker compose up
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs

## פיתוח מקומי

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# הפעל PostgreSQL דרך Docker
docker run -d -e POSTGRES_DB=insurance_db -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:16

export DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/insurance_db
alembic upgrade head
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## ריצת בדיקות

```bash
cd backend
pytest tests/ -v --cov=app
```

## ארכיטקטורה

```
backend/app/
  api/           ← FastAPI routers (thin controllers)
  application/   ← Services (business logic)
  domain/        ← Entities + interfaces (pure Python)
  infrastructure/ ← DB repositories, AI agent
```

## API

| Method | Path | תיאור |
|--------|------|--------|
| GET | /api/policies | רשימת פוליסות |
| POST | /api/policies | יצירת פוליסה |
| GET | /api/policies/{id} | פוליסה בודדת |
| PUT | /api/policies/{id} | עדכון פוליסה |
| DELETE | /api/policies/{id} | מחיקת פוליסה |
| POST | /api/documents/upload/{policy_id} | העלאת מסמך |
| POST | /api/analysis/{policy_id} | ניתוח AI |
| GET | /api/analysis/{policy_id} | היסטוריית ניתוחים |
| GET | /api/tasks | רשימת משימות |
| PUT | /api/tasks/{id} | עדכון סטטוס משימה |
