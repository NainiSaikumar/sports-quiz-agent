from duckduckgo_search import DDGS


class SportsWebSearch:
    def __init__(self):
        self.ddgs = DDGS()

    def search(self, sport, max_results=5):
        query = f"Latest {sport} news facts records tournaments"

        try:
            results = self.ddgs.text(
                query,
                max_results=max_results
            )

            contexts = []

            for result in results:
                title = result.get("title", "")
                body = result.get("body", "")

                contexts.append(f"{title}\n{body}")

            return contexts

        except Exception as e:
            print(f"Web Search Error: {e}")
            return []