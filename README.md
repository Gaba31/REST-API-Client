# REST API Client Project

A command-line based REST API Client built using **Python** and the **requests** library.

This project demonstrates how real-world applications interact with RESTful APIs by performing CRUD operations, handling HTTP status codes, managing custom exceptions, and following a clean modular architecture.

The application provides a menu-driven CLI to:

- Fetch all posts
- Fetch a post by ID
- Create a new post
- Update an existing post
- Delete a post

---

## 1. API Used

### JSONPlaceholder — Public Fake REST API

This project uses **JSONPlaceholder**, a free online REST API used for testing and prototyping.

Base URL: https://jsonplaceholder.typicode.com


It allows testing without modifying real production data.

---

## 2. Project Structure

```markdown
    REST API Client Project/
    │
    ├── api_clients/
    │   ├── __init__.py
    │   ├── client.py          # HTTP request handler
    │   ├── config.py          # API configuration
    │   ├── exceptions.py      # Custom exceptions
    │   ├── services.py        # Business logic layer
    │   └── main.py            # CLI entry point
    │
    ├── myenv/                 # Virtual environment
    │
    ├── Screenshots/           # Program output screenshots
    │   ├── Create_Post.png
    │   ├── Delete_Post.png
    │   ├── fetch_post.png
    │   ├── fetch_post_with_id.png
    │   └── Update_Post.png
    │
    ├── requirements.txt       # Project dependencies
    ├── .gitignore
    └── README.md              # Project documentation
    
```

## 3. Architecture Overview

The project follows a modular architecture that separates configuration, HTTP communication, and business logic.

### 3.1 config.py
- Stores API base URL
- Stores request headers
- Keeps API configuration separate from application logic

### 3.2 client.py
Handles low-level HTTP communication.

Supports:
- GET
- POST
- PUT
- DELETE

Responsibilities:
- Sends HTTP requests to the API
- Maps HTTP status codes to custom exceptions
- Provides centralized response handling

### 3.3 services.py
Calls `APIClient` methods and implements business logic.

Responsibilities:
- Calls API client methods
- Validates user input
- Handles exceptions
- Implements CRUD operations for `/posts`

Operations implemented:
- Fetch all posts
- Fetch post by ID
- Create post
- Update post
- Delete post


## 4. Run Application
```commandline
python main.py      
```
