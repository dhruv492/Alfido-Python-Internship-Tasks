# Task 2: API Integration & JSON Handling

## Goal

Demonstrate how Python communicates with an external API, handles JSON data, applies filtering logic, and handles API errors.

## API Used

This project uses the JSONPlaceholder public API:

```text
https://jsonplaceholder.typicode.com/posts
```

The API returns sample blog post data in JSON format.

## What This Script Does

1. Fetches post data using the `requests` library.
2. Parses the JSON response.
3. Searches posts using a keyword.
4. Saves matching posts to `output/filtered_posts.json`.
5. Handles network, timeout, HTTP, and JSON parsing errors.

## How To Run

Install dependencies from this task folder:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python api_json_handler.py
```

Optional keyword search:

```bash
python api_json_handler.py qui
```

## Expected Output

The terminal shows the number of posts fetched, the keyword used, and the matching posts found.

The `output` folder is generated automatically when the script runs and is not committed to Git.
