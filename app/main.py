from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .github import fetch_open_issues
from .index import IssueIndex

app = FastAPI(title="issue-semantic-search")
index = IssueIndex()


class IndexReq(BaseModel):
    repo: str
    limit: int = 200


@app.post("/index")
def build(req: IndexReq):
    issues = fetch_open_issues(req.repo, limit=req.limit)
    n = index.build(issues)
    return {"repo": req.repo, "indexed": n}


@app.get("/search")
def search(q: str, k: int = 5):
    if len(index) == 0:
        raise HTTPException(409, "no issues indexed yet")
    return {"results": index.search(q, k=k)}


class DupReq(BaseModel):
    title: str
    body: str = ""
    threshold: float = 0.8


@app.post("/duplicates")
def duplicates(req: DupReq):
    if len(index) == 0:
        raise HTTPException(409, "no issues indexed yet")
    hits = index.duplicates(f"{req.title}\n\n{req.body}", threshold=req.threshold)
    return {"likely_duplicates": hits}
