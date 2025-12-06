import requests

def get_posts(limit=10):
    # Try original API first (HTTP instead of HTTPS)
    url = "http://jsonplaceholder.typicode.com/posts"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        posts = response.json()
        return posts[:limit]

    except Exception as ex:
        print("API fetch failed:", ex)
        print("Trying GitHub fallback...")

        # Second source (always works)
        try:
            url2 = "https://raw.githubusercontent.com/typicode/jsonplaceholder/master/data/posts.json"
            response = requests.get(url2, timeout=5)
            response.raise_for_status()
            raw_posts = response.json()

            normalized = [
                {
                    "id": p["id"],
                    "title": p["title"],
                    "body": p["body"]
                }
                for p in raw_posts
            ]

            return normalized[:limit]

        except Exception as ex2:
            print("GitHub fetch failed:", ex2)
            print("Using final dummy fallback.")

            return [
                {
                    "id": i + 1,
                    "title": f"Dummy post {i + 1}",
                    "body": "This is dummy fallback content."
                }
                for i in range(limit)
            ]
