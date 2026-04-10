# Mini Twitter Backend

Minimal single-server backend for a Mini Twitter app using FastAPI and PostgreSQL.

## Features

- Create user
- Get user by id
- Create post
- Get all posts
- Get posts by user id
- Basic validation
- Pagination for posts
- Timestamps on users and posts

## Project Structure

```text
app/
  main.py
  routes/
  controllers/
  models/
  database/
requirements.txt
.env.example
README.md
```

## Tech Stack

- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic

## Database Schema

### users

- `id` integer primary key
- `username` unique, not null
- `created_at` timestamp

### posts

- `id` integer primary key
- `user_id` foreign key references `users.id`
- `content` text, not null
- `created_at` timestamp

## Local Setup

1. Create a PostgreSQL database named `mini_twitter`.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and update credentials if needed.
5. Start the server:

```bash
uvicorn app.main:app --reload
```

The app will run at `http://127.0.0.1:8000`.

## API Endpoints

### 1. Create User

- Method: `POST`
- URL: `/users`

Request:

```json
{
  "username": "alice"
}
```

Response `201 Created`:

```json
{
  "id": 1,
  "username": "alice",
  "created_at": "2026-04-09T10:00:00Z"
}
```

### 2. Get User By ID

- Method: `GET`
- URL: `/users/1`

Response `200 OK`:

```json
{
  "id": 1,
  "username": "alice",
  "created_at": "2026-04-09T10:00:00Z"
}
```

### 3. Create Post

- Method: `POST`
- URL: `/posts`

Request:

```json
{
  "user_id": 1,
  "content": "Hello from Mini Twitter"
}
```

Response `201 Created`:

```json
{
  "id": 1,
  "user_id": 1,
  "content": "Hello from Mini Twitter",
  "created_at": "2026-04-09T10:05:00Z"
}
```

### 4. Get All Posts

- Method: `GET`
- URL: `/posts?page=1&limit=10`

Response `200 OK`:

```json
{
  "page": 1,
  "limit": 10,
  "total": 1,
  "items": [
    {
      "id": 1,
      "user_id": 1,
      "content": "Hello from Mini Twitter",
      "created_at": "2026-04-09T10:05:00Z"
    }
  ]
}
```

### 5. Get Posts By User ID

- Method: `GET`
- URL: `/posts/user/1?page=1&limit=10`

Response `200 OK`:

```json
{
  "page": 1,
  "limit": 10,
  "total": 1,
  "items": [
    {
      "id": 1,
      "user_id": 1,
      "content": "Hello from Mini Twitter",
      "created_at": "2026-04-09T10:05:00Z"
    }
  ]
}
```

## Validation and Errors

- Empty `username` returns `422 Unprocessable Entity`
- Empty `content` returns `422 Unprocessable Entity`
- Non-existent `user_id` on post creation returns `404 Not Found`
- Duplicate `username` returns `409 Conflict`
- Invalid path or query values return `422 Unprocessable Entity`

## Notes

- Tables are created automatically on app startup using `SQLAlchemy create_all()`.
- Swagger docs are available at `http://127.0.0.1:8000/docs`.
# SystemDesign
