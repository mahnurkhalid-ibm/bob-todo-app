# Todo App - Flask Backend

A RESTful API backend for a todo application built with Flask and SQLAlchemy.

## Features

- ✅ Full CRUD operations for todos
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS enabled for frontend integration
- ✅ RESTful API design
- ✅ Input validation and error handling

## Project Structure

```
backend/
├── app.py              # Main Flask application with API routes
├── models.py           # SQLAlchemy Todo model
├── database.py         # Database initialization
├── requirements.txt    # Python dependencies
└── todos.db           # SQLite database (auto-generated)
├── tests/              # Test suite
│   ├── __init__.py
│   ├── test_api.py    # Comprehensive API tests
│   └── TEST_COVERAGE_REPORT.md
```

## Database Schema

**Todo Model:**
- `id` (Integer, Primary Key): Unique identifier
- `title` (String, Required): Todo title
- `description` (Text, Optional): Detailed description
- `completed` (Boolean, Default: False): Completion status
- `created_at` (DateTime): Creation timestamp

## API Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/api/todos` | Get all todos | None |
| GET | `/api/todos/<id>` | Get single todo | None |
| POST | `/api/todos` | Create new todo | `{"title": "string", "description": "string"}` |
| PUT | `/api/todos/<id>` | Update todo | `{"title": "string", "description": "string", "completed": boolean}` |
| DELETE | `/api/todos/<id>` | Delete todo | None |
| GET | `/api/health` | Health check | None |

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the backend directory:**
   ```bash
   cd todo-app/backend
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **The API will be available at:**
   ```
   http://localhost:5000
   ```

3. **Test the health endpoint:**
   ```bash
   curl http://localhost:5000/api/health
   ```

## API Usage Examples

### Create a Todo
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### Get All Todos
```bash
curl http://localhost:5000/api/todos
```

### Get Single Todo
```bash
curl http://localhost:5000/api/todos/1
```

### Update a Todo
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a Todo
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Response Format

### Success Response
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-03-09T19:27:00.000000"
}
```

### Error Response
```json
{
  "error": "Error message description"
}
```

## Development

### Database Reset

To reset the database, simply delete the `todos.db` file and restart the application:
```bash
rm todos.db
python app.py
```

### Debug Mode

The application runs in debug mode by default. To disable it for production:
```python
# In app.py, change:
app.run(debug=False, host='0.0.0.0', port=5000)
```

## Technologies Used

- **Flask 3.0.0** - Web framework
- **Flask-SQLAlchemy 3.1.1** - ORM for database operations
- **Flask-CORS 4.0.0** - Cross-Origin Resource Sharing support
- **SQLite** - Lightweight database

## Notes

- The database file (`todos.db`) is automatically created on first run
- CORS is enabled for all origins (configure for production use)
- All timestamps are in UTC
- The API returns JSON responses with appropriate HTTP status codes
## Testing

### Test Coverage

✅ **95% code coverage achieved** (exceeds 90% requirement)  
✅ **28 comprehensive test cases** covering all endpoints  
✅ **All tests passing** with fast execution time

See [TEST_COVERAGE_REPORT.md](tests/TEST_COVERAGE_REPORT.md) for detailed coverage analysis.

### Running Tests

**Run all tests:**
```bash
cd todo-app/backend
source venv/bin/activate
python -m pytest tests/test_api.py -v
```

**Run with coverage report:**
```bash
python -m pytest tests/test_api.py -v --cov=. --cov-report=term-missing
```

**Generate HTML coverage report:**
```bash
python -m pytest tests/test_api.py --cov=. --cov-report=html
# Open htmlcov/index.html in browser
```

### Test Categories

- **Health Check Tests**: API health endpoint
- **GET Tests**: Retrieve todos (all and by ID)
- **POST Tests**: Create todos with validation
- **PUT Tests**: Update todos with field validation
- **DELETE Tests**: Delete todos and verify
- **Integration Tests**: Full CRUD workflows
