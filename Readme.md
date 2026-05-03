# Todo FastAPI

A simple Todo application built with FastAPI.

## Features

- Create, read, update, and delete todos
- Fast and asynchronous API
- Easy to use and extend

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Running the Application

Start the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `GET /todos` - Get all todos
- `POST /todos` - Create a new todo
- `GET /todos/{id}` - Get a specific todo
- `PUT /todos/{id}` - Update a todo
- `DELETE /todos/{id}` - Delete a todo

## Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.