"""
Task 2: API Integration & JSON Handling

This script fetches JSON data from a public API, parses it, applies keyword
filtering, saves matching results, and handles API-related errors.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
DEFAULT_KEYWORD = "qui"


def fetch_posts() -> list[dict[str, Any]]:
    """Fetch posts from the API and return the parsed JSON list."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()

        if not isinstance(data, list):
            raise ValueError("API response was not a list of posts.")

        return data
    except requests.exceptions.Timeout as error:
        raise RuntimeError("The API request timed out. Please try again.") from error
    except requests.exceptions.HTTPError as error:
        raise RuntimeError(f"API returned an HTTP error: {error}") from error
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Network/API request failed: {error}") from error
    except ValueError as error:
        raise RuntimeError(f"Could not parse API JSON correctly: {error}") from error


def search_posts(posts: list[dict[str, Any]], keyword: str) -> list[dict[str, Any]]:
    """Return posts where the keyword appears in the title or body."""
    keyword_lower = keyword.lower()
    results = []

    for post in posts:
        title = str(post.get("title", ""))
        body = str(post.get("body", ""))

        if keyword_lower in title.lower() or keyword_lower in body.lower():
            results.append(
                {
                    "id": post.get("id"),
                    "userId": post.get("userId"),
                    "title": title,
                    "body": body,
                }
            )

    return results


def save_results(results: list[dict[str, Any]], keyword: str) -> Path:
    """Save filtered API results to a JSON file."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR / "filtered_posts.json"

    payload = {
        "api_url": API_URL,
        "keyword": keyword,
        "match_count": len(results),
        "results": results,
    }

    output_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return output_file


def print_summary(posts: list[dict[str, Any]], results: list[dict[str, Any]], keyword: str, output_file: Path) -> None:
    """Print a readable terminal summary for documentation screenshots."""
    print("Task 2: API Integration & JSON Handling")
    print(f"API URL: {API_URL}")
    print(f"Total posts fetched: {len(posts)}")
    print(f"Search keyword: {keyword}")
    print(f"Matching posts found: {len(results)}")
    print(f"Saved filtered results to: {output_file}")

    print("\nFirst 5 matching post titles:")
    for post in results[:5]:
        print(f"- #{post['id']}: {post['title']}")


def main() -> None:
    """Run the API fetching, filtering, and JSON output workflow."""
    keyword = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_KEYWORD

    try:
        posts = fetch_posts()
        results = search_posts(posts, keyword)
        output_file = save_results(results, keyword)
        print_summary(posts, results, keyword, output_file)
    except RuntimeError as error:
        print(f"Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()

