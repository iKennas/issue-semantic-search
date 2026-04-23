from app.index import IssueIndex


def make_issue(n, title, body=""):
    return {"number": n, "title": title, "url": f"http://x/{n}", "body": body}


def test_search_ranks_relevant_first():
    idx = IssueIndex()
    idx.build(
        [
            make_issue(1, "memory leak when reloading config"),
            make_issue(2, "typo in the documentation"),
            make_issue(3, "add dark mode to settings"),
        ]
    )
    top = idx.search("config reload leaks memory", k=1)[0]
    assert top["number"] == 1


def test_duplicates_threshold():
    idx = IssueIndex()
    idx.build([make_issue(1, "crash on startup when file missing")])
    dups = idx.duplicates("crash on startup when file missing", threshold=0.9)
    assert dups and dups[0]["number"] == 1


def test_empty_index():
    assert IssueIndex().search("anything") == []
