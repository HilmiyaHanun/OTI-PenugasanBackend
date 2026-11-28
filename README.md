
# Task Management API

RESTful API untuk mengelola tugas kuliah berdasarkan sisa hari menuju deadline dan tingkat prioritas.

## Features
- User registration and login
- JWT authentication
- Add, view, update, and delete tasks
- Automatic task priority classification
- Task ownership and user data isolation
- Input validation
- Password hashing
- SQLite database

## Technologies
- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-JWT-Extended
- Werkzeug Security

## Task Priority
| Remaining Days | Priority |
|---|---|
| 0–1 days | URGENT |
| 2–3 days | HIGH |
| 4–6 days | MEDIUM |
| More than 6 days | LOW |

## API Endpoints
| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | /register | Register a new user | No |
| POST | /login | Login and obtain JWT | No |
| POST | /tasks | Add a task | Yes |
| GET | /tasks | View all user's tasks | Yes |
| GET | /tasks/<task_id> | View task details | Yes |
| PUT | /tasks/<task_id> | Update a task | Yes |
| DELETE | /tasks/<task_id> | Delete a task | Yes |

## Authentication
Protected endpoints require a JWT access token.

Include the token in the request header:

Authorization: Bearer <your_access_token>

## Database Structure
### User
- id
- username
- password (hashed)

### Task
- id
- matKul
- sisaHari
- prioritas
- user_id

Each task belongs to one user.

## Security
- JWT authentication
- Password hashing
- User-specific task access
- Input validation
- Unauthorized access protection
- SQLAlchemy ORM for database operations

## Testing
The API has been tested using Flask's test client.

Tests include:
- Registration and login
- Task creation, retrieval, update, and deletion
- Access without authentication
- Invalid input validation
- User data isolation

## Installation
Install dependencies:

pip install flask flask-sqlalchemy flask-jwt-extended

Run the application:

python app.py

The database is created automatically when the application starts.

## Postman API Documentation

Postman Collection berisi seluruh request untuk menguji API,
termasuk authentication, task management, dan security testing.

Import collection melalui file berikut:

[Download Postman Collection](./postman_collection.json)
