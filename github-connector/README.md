# GitHub Connector (FastAPI)

## Setup
pip install -r requirements.txt

## Run
uvicorn app.main:app --reload

## Endpoints
- GET /repos?username=xxx
- GET /issues?owner=xxx&repo=xxx
- POST /create-issue
