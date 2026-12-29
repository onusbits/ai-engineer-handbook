from types import SimpleNamespace


class FakeClient:
    """Gemini client-a pola; quota selavaagaadhu."""

    def __init__(self, reply="The candidate knows Python [1]."):
        self.llm_calls = 0
        self.models = SimpleNamespace(embed_content=self._embed)
        self.interactions = SimpleNamespace(create=self._create)
        self.reply = reply

    def _embed(self, **kwargs):
        return SimpleNamespace(embeddings=[SimpleNamespace(values=[0.1, 0.2])])

    def _create(self, **kwargs):
        self.llm_calls += 1
        return SimpleNamespace(output_text=self.reply)


class FakeCollection:
    def __init__(self, distances):
        self.distances = distances

    def query(self, query_embeddings, n_results, where):
        n = len(self.distances)
        return {
            "ids": [[f"skills_{i}" for i in range(n)]],
            "documents": [[f"chunk {i}" for i in range(n)]],
            "metadatas": [[{"section": "skills"}] * n],
            "distances": [self.distances],
        }
