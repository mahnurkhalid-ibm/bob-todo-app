"""
Comprehensive unit tests for the Todo API endpoints.
Tests cover all CRUD operations with various scenarios including edge cases.
"""
import unittest
import json
import sys
import os

# Add parent directory to path to import app modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app
from database import db
from models import Todo


class TodoAPITestCase(unittest.TestCase):
    """Test case for Todo API endpoints."""
    
    def setUp(self):
        """Set up test client and initialize test database before each test."""
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Clean up database after each test."""
        with app.app_context():
            db.session.remove()
            db.drop_all()
    
    def create_sample_todo(self, title="Test Todo", description="Test Description"):
        """Helper method to create a sample todo."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': title,
                                       'description': description
                                   }),
                                   content_type='application/json')
        return json.loads(response.data)
    
    # ==================== Health Check Tests ====================
    
    def test_health_check(self):
        """Test the health check endpoint."""
        response = self.client.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'healthy')
        self.assertIn('message', data)
    
    # ==================== GET /api/todos Tests ====================
    
    def test_get_todos_empty(self):
        """Test getting todos when database is empty."""
        response = self.client.get('/api/todos')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data, [])
        self.assertIsInstance(data, list)
    
    def test_get_todos_with_data(self):
        """Test getting todos when database has data."""
        # Create sample todos
        self.create_sample_todo("Todo 1", "Description 1")
        self.create_sample_todo("Todo 2", "Description 2")
        self.create_sample_todo("Todo 3", "Description 3")
        
        response = self.client.get('/api/todos')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 3)
        self.assertIsInstance(data, list)
        
        # Verify todos are ordered by created_at descending
        self.assertEqual(data[0]['title'], "Todo 3")
        self.assertEqual(data[1]['title'], "Todo 2")
        self.assertEqual(data[2]['title'], "Todo 1")
    
    def test_get_todos_structure(self):
        """Test that returned todos have correct structure."""
        self.create_sample_todo("Test Todo", "Test Description")
        
        response = self.client.get('/api/todos')
        data = json.loads(response.data)
        
        todo = data[0]
        self.assertIn('id', todo)
        self.assertIn('title', todo)
        self.assertIn('description', todo)
        self.assertIn('completed', todo)
        self.assertIn('created_at', todo)
    
    # ==================== GET /api/todos/<id> Tests ====================
    
    def test_get_single_todo_success(self):
        """Test getting a single todo by ID."""
        created_todo = self.create_sample_todo("Single Todo", "Single Description")
        todo_id = created_todo['id']
        
        response = self.client.get(f'/api/todos/{todo_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        self.assertEqual(data['id'], todo_id)
        self.assertEqual(data['title'], "Single Todo")
        self.assertEqual(data['description'], "Single Description")
        self.assertEqual(data['completed'], False)
    
    def test_get_single_todo_not_found(self):
        """Test getting a non-existent todo."""
        response = self.client.get('/api/todos/999')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Todo not found')
    
    # ==================== POST /api/todos Tests ====================
    
    def test_create_todo_success(self):
        """Test creating a new todo with valid data."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': 'New Todo',
                                       'description': 'New Description'
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        
        self.assertIn('id', data)
        self.assertEqual(data['title'], 'New Todo')
        self.assertEqual(data['description'], 'New Description')
        self.assertEqual(data['completed'], False)
        self.assertIn('created_at', data)
    
    def test_create_todo_without_description(self):
        """Test creating a todo without description (optional field)."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': 'Todo without description'
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Todo without description')
        self.assertIsNone(data['description'])
    
    def test_create_todo_with_empty_description(self):
        """Test creating a todo with empty description."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': 'Todo with empty desc',
                                       'description': ''
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertIsNone(data['description'])
    
    def test_create_todo_missing_title(self):
        """Test creating a todo without title (required field)."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'description': 'Description only'
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Title is required')
    
    def test_create_todo_empty_title(self):
        """Test creating a todo with empty title."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': '',
                                       'description': 'Description'
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_create_todo_whitespace_title(self):
        """Test creating a todo with whitespace-only title."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': '   ',
                                       'description': 'Description'
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_create_todo_no_data(self):
        """Test creating a todo with no JSON data."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({}),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_create_todo_trims_whitespace(self):
        """Test that title and description are trimmed."""
        response = self.client.post('/api/todos',
                                   data=json.dumps({
                                       'title': '  Trimmed Title  ',
                                       'description': '  Trimmed Description  '
                                   }),
                                   content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Trimmed Title')
        self.assertEqual(data['description'], 'Trimmed Description')
    
    # ==================== PUT /api/todos/<id> Tests ====================
    
    def test_update_todo_title(self):
        """Test updating only the title of a todo."""
        created_todo = self.create_sample_todo("Original Title", "Original Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'title': 'Updated Title'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Updated Title')
        self.assertEqual(data['description'], 'Original Description')
        self.assertEqual(data['completed'], False)
    
    def test_update_todo_description(self):
        """Test updating only the description of a todo."""
        created_todo = self.create_sample_todo("Title", "Original Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'description': 'Updated Description'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Title')
        self.assertEqual(data['description'], 'Updated Description')
    
    def test_update_todo_completed(self):
        """Test updating the completed status of a todo."""
        created_todo = self.create_sample_todo("Title", "Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'completed': True
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['completed'], True)
    
    def test_update_todo_all_fields(self):
        """Test updating all fields of a todo."""
        created_todo = self.create_sample_todo("Original", "Original Desc")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'title': 'Updated Title',
                                      'description': 'Updated Description',
                                      'completed': True
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Updated Title')
        self.assertEqual(data['description'], 'Updated Description')
        self.assertEqual(data['completed'], True)
    
    def test_update_todo_not_found(self):
        """Test updating a non-existent todo."""
        response = self.client.put('/api/todos/999',
                                  data=json.dumps({
                                      'title': 'Updated'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Todo not found')
    
    def test_update_todo_empty_title(self):
        """Test updating a todo with empty title."""
        created_todo = self.create_sample_todo("Title", "Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'title': ''
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Title cannot be empty')
    
    def test_update_todo_invalid_completed_type(self):
        """Test updating completed with non-boolean value."""
        created_todo = self.create_sample_todo("Title", "Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'completed': 'true'  # String instead of boolean
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Completed must be a boolean')
    
    def test_update_todo_no_data(self):
        """Test updating a todo with no data."""
        created_todo = self.create_sample_todo("Title", "Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({}),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'No data provided')
    
    def test_update_todo_clear_description(self):
        """Test clearing description by setting it to empty string."""
        created_todo = self.create_sample_todo("Title", "Description")
        todo_id = created_todo['id']
        
        response = self.client.put(f'/api/todos/{todo_id}',
                                  data=json.dumps({
                                      'description': ''
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsNone(data['description'])
    
    # ==================== DELETE /api/todos/<id> Tests ====================
    
    def test_delete_todo_success(self):
        """Test deleting an existing todo."""
        created_todo = self.create_sample_todo("To Delete", "Will be deleted")
        todo_id = created_todo['id']
        
        response = self.client.delete(f'/api/todos/{todo_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'Todo deleted successfully')
        
        # Verify todo is actually deleted
        get_response = self.client.get(f'/api/todos/{todo_id}')
        self.assertEqual(get_response.status_code, 404)
    
    def test_delete_todo_not_found(self):
        """Test deleting a non-existent todo."""
        response = self.client.delete('/api/todos/999')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Todo not found')
    
    def test_delete_todo_verify_others_remain(self):
        """Test that deleting one todo doesn't affect others."""
        todo1 = self.create_sample_todo("Todo 1", "Description 1")
        todo2 = self.create_sample_todo("Todo 2", "Description 2")
        todo3 = self.create_sample_todo("Todo 3", "Description 3")
        
        # Delete middle todo
        self.client.delete(f'/api/todos/{todo2["id"]}')
        
        # Verify others still exist
        response = self.client.get('/api/todos')
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
        
        ids = [todo['id'] for todo in data]
        self.assertIn(todo1['id'], ids)
        self.assertIn(todo3['id'], ids)
        self.assertNotIn(todo2['id'], ids)
    
    # ==================== Integration Tests ====================
    
    def test_full_crud_workflow(self):
        """Test complete CRUD workflow."""
        # Create
        create_response = self.client.post('/api/todos',
                                          data=json.dumps({
                                              'title': 'Workflow Todo',
                                              'description': 'Testing workflow'
                                          }),
                                          content_type='application/json')
        self.assertEqual(create_response.status_code, 201)
        todo = json.loads(create_response.data)
        todo_id = todo['id']
        
        # Read
        read_response = self.client.get(f'/api/todos/{todo_id}')
        self.assertEqual(read_response.status_code, 200)
        
        # Update
        update_response = self.client.put(f'/api/todos/{todo_id}',
                                         data=json.dumps({
                                             'completed': True
                                         }),
                                         content_type='application/json')
        self.assertEqual(update_response.status_code, 200)
        updated_todo = json.loads(update_response.data)
        self.assertTrue(updated_todo['completed'])
        
        # Delete
        delete_response = self.client.delete(f'/api/todos/{todo_id}')
        self.assertEqual(delete_response.status_code, 200)
        
        # Verify deletion
        verify_response = self.client.get(f'/api/todos/{todo_id}')
        self.assertEqual(verify_response.status_code, 404)
    
    def test_multiple_todos_independence(self):
        """Test that multiple todos are independent."""
        todo1 = self.create_sample_todo("Todo 1", "Desc 1")
        todo2 = self.create_sample_todo("Todo 2", "Desc 2")
        
        # Update todo1
        self.client.put(f'/api/todos/{todo1["id"]}',
                       data=json.dumps({'completed': True}),
                       content_type='application/json')
        
        # Verify todo2 is unchanged
        response = self.client.get(f'/api/todos/{todo2["id"]}')
        data = json.loads(response.data)
        self.assertFalse(data['completed'])


if __name__ == '__main__':
    unittest.main()

# Made with Bob
