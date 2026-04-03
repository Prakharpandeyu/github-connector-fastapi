from fastapi import FastAPI, Query
from app.models import IssueRequest
import app.service as service

app = FastAPI(title="GitHub Connector API")

@app.get("/")
def home():
    return {"message": "GitHub Connector Running"}

@app.get("/repos")
def get_repos(username: str = Query(...)):
    return service.get_repositories(username)

@app.get("/issues")
def get_issues(owner: str, repo: str):
    return service.get_issues(owner, repo)

@app.post("/create-issue")
def create_issue(owner: str, repo: str, request: IssueRequest):
    return service.create_issue(owner, repo, request.title, request.body)
