import requests
from app.config import GITHUB_API_URL, GITHUB_TOKEN

def get_headers():
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }

def get_repositories(username: str):
    url = f"{GITHUB_API_URL}/users/{username}/repos"
    response = requests.get(url, headers=get_headers())
    return response.json()

def get_issues(owner: str, repo: str):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    response = requests.get(url, headers=get_headers())
    return response.json()

def create_issue(owner: str, repo: str, title: str, body: str):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    payload = {
        "title": title,
        "body": body
    }
    response = requests.post(url, json=payload, headers=get_headers())
    return response.json()
