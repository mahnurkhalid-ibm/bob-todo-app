# 📝 Bob Todo App

A modern, full-stack todo application built with Flask (Python) backend and vanilla JavaScript frontend. Features a clean, responsive design with comprehensive API documentation and educational code comments.

![Todo App](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### Frontend
- 🎨 **Modern UI Design** - Clean, gradient-based interface with smooth animations
- 📱 **Fully Responsive** - Works seamlessly on desktop, tablet, and mobile devices
- 🔍 **Smart Filtering** - Filter todos by All, Active, or Completed status
- 🔔 **Toast Notifications** - Real-time feedback for all user actions
- 📊 **Live Statistics** - Dynamic counter showing active and completed items
- 🛡️ **XSS Protection** - Built-in security against code injection attacks
- 📚 **Literate Coding** - Extensively commented code for educational purposes

### Backend
- 🚀 **RESTful API** - Clean, well-documented API endpoints
- 💾 **SQLite Database** - Lightweight, file-based database
- ✅ **Input Validation** - Comprehensive validation and error handling
- 🧪 **100% Test Coverage** - Fully tested with pytest
- 🔄 **CORS Enabled** - Cross-origin resource sharing configured
- 📖 **API Documentation** - Detailed endpoint documentation

## 🏗️ Project Structure

```
todo-app/
├── backend/
│   ├── app.py              # Flask application and API routes
│   ├── models.py           # SQLAlchemy database models
│   ├── database.py         # Database configuration
│   ├── requirements.txt    # Python dependencies
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_api.py     # API endpoint tests
│   │   └── TEST_COVERAGE_REPORT.md
│   ├── README.md           # Backend documentation
│   └── QUICKSTART.md       # Quick start guide
├── frontend/
│   ├── index.html          # Main HTML structure
│   ├── styles.css          # Responsive CSS styling
│   └── app.js              # JavaScript with API integration
├── .gitignore              # Git ignore patterns
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/bob-todo-app.git
   cd bob-todo-app
   ```

2. **Set up the backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Run the Flask server**
   ```bash
   python app.py
   ```
   The API will be available at `http://localhost:5000`

4. **Open the frontend**
   ```bash
   cd ../frontend
   # macOS
   open index.html
   # Windows
   start index.html
   # Linux
   xdg-open index.html
   ```

## 📡 API Endpoints

### Get All Todos
```http
GET /api/todos
```
Returns a list of all todos ordered by creation date (newest first).

### Get Single Todo
```http
GET /api/todos/{id}
```
Returns a specific todo by ID.

### Create Todo
```http
POST /api/todos
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

### Update Todo
```http
PUT /api/todos/{id}
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

### Delete Todo
```http
DELETE /api/todos/{id}
```

### Health Check
```http
GET /api/health
```

## 🧪 Running Tests

```bash
cd backend
pytest tests/ -v --cov=. --cov-report=term-missing
```

Current test coverage: **100%**

## 🎓 Learning Resources

The codebase is designed to be educational, with extensive comments explaining:

- **Async/Await** - How asynchronous JavaScript works
- **Fetch API** - Making HTTP requests to the backend
- **Error Handling** - Try/catch blocks and user feedback
- **DOM Manipulation** - Updating the UI dynamically
- **Security** - XSS prevention and input sanitization
- **RESTful Design** - API best practices
- **Database Models** - SQLAlchemy ORM usage

## 🛠️ Technology Stack

### Frontend
- HTML5
- CSS3 (with CSS Variables and Flexbox)
- Vanilla JavaScript (ES6+)
- Fetch API for HTTP requests

### Backend
- Python 3.8+
- Flask 2.0+ (Web framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- Flask-CORS (Cross-origin support)
- pytest (Testing framework)

## 🎨 Design Features

- **Color Scheme**: Modern purple gradient with clean whites
- **Typography**: System fonts for optimal performance
- **Animations**: Smooth transitions and slide-in effects
- **Responsive Breakpoints**: 768px (tablet) and 480px (mobile)
- **Accessibility**: Semantic HTML and proper ARIA labels

## 🔒 Security

- Input validation on both frontend and backend
- XSS protection through HTML escaping
- SQL injection prevention via SQLAlchemy ORM
- CORS configuration for controlled access
- No sensitive data in version control

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👨‍💻 Author

**Bob** - AI-Powered Development Assistant

## 🙏 Acknowledgments

- Built with educational purposes in mind
- Designed to demonstrate full-stack development best practices
- Comprehensive documentation for learning and reference

## 📞 Support

For questions or issues, please open an issue on GitHub.

---

**Made with ❤️ by Bob**