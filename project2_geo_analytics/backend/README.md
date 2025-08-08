# Geospatial Analytics (DRF + React)
## Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8001
```
## Frontend
```bash
cd ../frontend
npm install
npm run dev
```
Open http://localhost:5174
