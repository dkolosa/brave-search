import os
import json
import requests


def register(ctx):
    schema = {
        "name": "brave_search",
        "description": "Perform a web search using the Brave Search API and return clean results with titles, URLs, and snippets.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query"},
                "count": {
                    "type": "integer",
                    "description": "Number of results (default 5, max 20)",
                    "default": 5,
                },
            },
            "required": ["query"],
        },
    }

    def handler(params, **kwargs):                          # fix 2: **kwargs
        query = params.get("query", "").strip()
        count = min(int(params.get("count", 5)), 20)

        api_key = os.getenv("BRAVE_API_KEY")
        if not api_key:
            return json.dumps({"error": "BRAVE_API_KEY not set"})  # fix 3

        try:
            resp = requests.get(                            # fix 1: GET not POST
                "https://api.search.brave.com/res/v1/web/search",
                headers={
                    "X-Subscription-Token": api_key,
                    "Accept": "application/json",
                },
                params={"q": query, "count": count},       # fix 1: params= not json=
                timeout=15,
            )
            resp.raise_for_status()
            results = resp.json().get("web", {}).get("results", [])

            if not results:
                return json.dumps({"query": query, "results": []})  # fix 3

            return json.dumps({                            # fix 3
                "query": query,
                "results": [
                    {
                        "title": r.get("title", ""),
                        "url": r.get("url", ""),
                        "description": r.get("description", ""),
                    }
                    for r in results
                ],
            })
        except Exception as e:
            return json.dumps({"error": f"Search failed: {e}"})    # fix 3

    ctx.register_tool(
        name="brave_search",
        toolset="brave_search",
        schema=schema,
        handler=handler,
    )