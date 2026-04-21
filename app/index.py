from .embed import cosine, embed


class IssueIndex:
    def __init__(self):
        self.items = []  # each: {number, title, url, vec}

    def __len__(self):
        return len(self.items)

    def build(self, issues):
        texts = [f"{i['title']}\n\n{i['body']}" for i in issues]
        vecs = embed(texts) if texts else []
        self.items = [
            {"number": i["number"], "title": i["title"], "url": i["url"], "vec": v}
            for i, v in zip(issues, vecs)
        ]
        return len(self.items)

    def search(self, query, k=5):
        if not self.items:
            return []
        qvec = embed([query])[0]
        ranked = sorted(
            (
                {
                    "number": it["number"],
                    "title": it["title"],
                    "url": it["url"],
                    "score": round(cosine(qvec, it["vec"]), 4),
                }
                for it in self.items
            ),
            key=lambda r: r["score"],
            reverse=True,
        )
        return ranked[:k]

    def duplicates(self, text, threshold=0.8, k=5):
        return [r for r in self.search(text, k=k) if r["score"] >= threshold]
