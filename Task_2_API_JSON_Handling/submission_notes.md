# Task 2 Submission Notes

## Project Title

API Integration & JSON Handling

## Objective

The objective of this task is to show how Python can fetch data from an external API, parse JSON, apply filtering logic, save the filtered result, and handle API errors.

## API Used

JSONPlaceholder posts API:

```text
https://jsonplaceholder.typicode.com/posts
```

## Code Explanation

The script uses the `requests` library to send a GET request to the API. After receiving the response, it checks for HTTP errors and parses the JSON response into Python data.

The search function checks each post title and body for a keyword. Matching posts are stored in a list with selected fields such as `id`, `userId`, `title`, and `body`.

The filtered result is saved to `output/filtered_posts.json` using the `json` module. The script includes error handling for timeout errors, HTTP errors, network failures, and invalid JSON responses.

## Sample Terminal Output

```text
Task 2: API Integration & JSON Handling
API URL: https://jsonplaceholder.typicode.com/posts
Total posts fetched: 100
Search keyword: qui
Matching posts found: 89
Saved filtered results to: output/filtered_posts.json

First 5 matching post titles:
- #1: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
- #2: qui est esse
- #3: ea molestias quasi exercitationem repellat qui ipsa sit aut
- #4: eum et est occaecati
- #5: nesciunt quas odio
```

## Generated Files

- `output/filtered_posts.json`

## Screenshots To Add

- Code editor showing `api_json_handler.py`.
- Terminal after running `python api_json_handler.py`.
- Output folder showing `filtered_posts.json`.
- JSON file preview showing filtered API results.

