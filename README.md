# issue-semantic-search

Pulls all the open issues from a GitHub repo, embeds their title + body, and
serves a small API so you can search them in plain English or check whether a
new issue is a likely duplicate of an existing one before you file it.

Handy for maintainers drowning in "is this the same bug?" triage.

## Run

```bash
pip install -r requirements.txt
export GITHUB_TOKEN=ghp_...        # optional, raises the rate limit
uvicorn app.main:app --reload
```

## Endpoints

```bash
# index a repo (owner/name)
curl -X POST localhost:8000/index -d '{"repo":"pallets/flask"}' -H 'content-type: application/json'

# free-text search
curl "localhost:8000/search?q=memory+leak+on+reload&k=5"

# duplicate check for a draft issue
curl -X POST localhost:8000/duplicates -H 'content-type: application/json' \
  -d '{"title":"App crashes when config missing","body":"...","threshold":0.8}'
```

Embeddings use OpenAI when `OPENAI_API_KEY` is set, otherwise a local hashing
embedder so it runs offline.

## License

MIT
