"""
Flask backend application for Todo app with RESTful API endpoints.
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db, init_db
from models import Todo

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable CORS for all routes
CORS(app)

# Initialize database
init_db(app)


@app.route('/api/todos', methods=['GET'])
def get_todos():
    """
    Get all todos.
    
    Returns:
        JSON: List of all todo items
    """
    try:
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return jsonify([todo.to_dict() for todo in todos]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """
    Get a single todo by ID.
    
    Args:
        todo_id: ID of the todo to retrieve
        
    Returns:
        JSON: Todo item or error message
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """
    Create a new todo.
    
    Expected JSON body:
        {
            "title": "string (required)",
            "description": "string (optional)"
        }
        
    Returns:
        JSON: Created todo item
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or 'title' not in data or not data['title'].strip():
            return jsonify({'error': 'Title is required'}), 400
        
        # Create new todo
        new_todo = Todo(
            title=data['title'].strip(),
            description=data.get('description', '').strip() or None
        )
        
        db.session.add(new_todo)
        db.session.commit()
        
        return jsonify(new_todo.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update an existing todo.
    
    Args:
        todo_id: ID of the todo to update
        
    Expected JSON body (all fields optional):
        {
            "title": "string",
            "description": "string",
            "completed": boolean
        }
        
    Returns:
        JSON: Updated todo item or error message
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update fields if provided
        if 'title' in data:
            if not data['title'].strip():
                return jsonify({'error': 'Title cannot be empty'}), 400
            todo.title = data['title'].strip()
        
        if 'description' in data:
            todo.description = data['description'].strip() or None
        
        if 'completed' in data:
            if not isinstance(data['completed'], bool):
                return jsonify({'error': 'Completed must be a boolean'}), 400
            todo.completed = data['completed']
        
        db.session.commit()
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a todo.
    
    Args:
        todo_id: ID of the todo to delete
        
    Returns:
        JSON: Success message or error
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        db.session.delete(todo)
        db.session.commit()
        
        return jsonify({'message': 'Todo deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint.
    
    Returns:
        JSON: Status message
    """
    return jsonify({'status': 'healthy', 'message': 'Todo API is running'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with Bob
