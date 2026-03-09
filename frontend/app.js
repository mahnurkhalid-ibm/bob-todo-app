/*
 * ============================================================================
 * TODO APP - FRONTEND JAVASCRIPT
 * ============================================================================
 * 
 * This file handles all the interactive functionality of our todo application.
 * It communicates with a backend API to create, read, update, and delete todos.
 * 
 * KEY CONCEPTS COVERED:
 * - Async/Await for handling asynchronous operations
 * - Fetch API for making HTTP requests
 * - DOM manipulation for updating the user interface
 * - Event handling for user interactions
 * - Error handling with try/catch blocks
 */

// ============================================================================
// API CONFIGURATION
// ============================================================================

/*
 * API_BASE_URL: The base URL where our backend server is running
 * 
 * This is the address of our Flask backend server. All API requests will be
 * sent to this URL with different endpoints appended (e.g., /todos, /todos/1)
 * 
 * Note: In production, this would be your actual domain (e.g., https://api.myapp.com)
 */
const API_BASE_URL = 'http://localhost:5001/api';

// ============================================================================
// DOM ELEMENT REFERENCES
// ============================================================================

/*
 * We store references to HTML elements that we'll need to interact with.
 * This is more efficient than searching for them every time we need them.
 * 
 * getElementById() finds an element by its unique 'id' attribute
 * querySelectorAll() finds all elements matching a CSS selector
 */
const todoForm = document.getElementById('todoForm');
const todoTitleInput = document.getElementById('todoTitle');
const todoDescriptionInput = document.getElementById('todoDescription');
const todoList = document.getElementById('todoList');
const emptyState = document.getElementById('emptyState');
const todoCount = document.getElementById('todoCount');
const filterButtons = document.querySelectorAll('.filter-btn');
const notification = document.getElementById('notification');

// ============================================================================
// APPLICATION STATE
// ============================================================================

/*
 * State variables keep track of the current state of our application
 * 
 * todos: An array that stores all our todo items
 * currentFilter: Tracks which filter is active ('all', 'active', or 'completed')
 * 
 * These variables act as the "single source of truth" for our app's data
 */
let todos = [];
let currentFilter = 'all';

// ============================================================================
// INITIALIZATION
// ============================================================================

/*
 * DOMContentLoaded event fires when the HTML document has been completely loaded
 * 
 * We wait for this event to ensure all HTML elements exist before we try to
 * interact with them. This prevents errors from trying to access elements
 * that haven't been created yet.
 */
document.addEventListener('DOMContentLoaded', () => {
    loadTodos();           // Fetch todos from the server
    setupEventListeners(); // Set up all our event handlers
});

// ============================================================================
// EVENT LISTENER SETUP
// ============================================================================

/*
 * setupEventListeners: Attaches event handlers to interactive elements
 * 
 * Event listeners "listen" for user actions (clicks, form submissions, etc.)
 * and execute code when those actions occur.
 */
function setupEventListeners() {
    // Listen for form submission (when user presses Enter or clicks Add button)
    todoForm.addEventListener('submit', handleAddTodo);
    
    // Set up click handlers for each filter button
    filterButtons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            // e.target is the element that was clicked
            // dataset.filter accesses the 'data-filter' attribute
            currentFilter = e.target.dataset.filter;
            updateFilterButtons();
            renderTodos();
        });
    });
}

// ============================================================================
// API FUNCTIONS
// ============================================================================

/*
 * These functions handle communication with our backend server.
 * They use the Fetch API to make HTTP requests.
 * 
 * WHY ASYNC/AWAIT?
 * ----------------
 * Network requests take time - we don't know exactly when the server will respond.
 * 
 * async/await allows us to write asynchronous code that looks synchronous:
 * - 'async' before a function means it returns a Promise
 * - 'await' pauses execution until the Promise resolves
 * - This makes our code easier to read and understand
 * 
 * Without async/await, we'd need to use callbacks or .then() chains, which
 * can become messy and hard to follow (known as "callback hell")
 */

/**
 * loadTodos: Fetches all todos from the server
 * 
 * WHAT HAPPENS HERE:
 * 1. We make a GET request to the /todos endpoint
 * 2. We wait for the server's response
 * 3. We convert the response to JSON format
 * 4. We update our local todos array
 * 5. We update the UI to show the todos
 * 
 * ERROR HANDLING:
 * The try/catch block catches any errors that occur during the process.
 * If something goes wrong (network error, server error, etc.), we show
 * an error message to the user instead of crashing the app.
 */
async function loadTodos() {
    try {
        // fetch() makes an HTTP request and returns a Promise
        // await pauses here until the server responds
        const response = await fetch(`${API_BASE_URL}/todos`);
        
        // Check if the request was successful (status code 200-299)
        if (!response.ok) throw new Error('Failed to load todos');
        
        // Parse the JSON response body
        // The server sends data as JSON text, we convert it to JavaScript objects
        todos = await response.json();
        
        // Update the user interface with the new data
        renderTodos();
        updateStats();
    } catch (error) {
        // If anything goes wrong, show an error notification
        showNotification('Failed to load todos', 'error');
        console.error('Error loading todos:', error);
    }
}

/**
 * createTodo: Sends a new todo to the server
 * 
 * @param {string} title - The todo's title (required)
 * @param {string} description - The todo's description (optional)
 * @returns {Promise<Object>} The created todo object from the server
 * 
 * HTTP METHOD: POST
 * POST is used to create new resources on the server
 * 
 * REQUEST BODY:
 * We send data to the server as JSON in the request body.
 * The server reads this data to create the new todo.
 */
async function createTodo(title, description) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST',  // POST = create new resource
            headers: {
                // Tell the server we're sending JSON data
                'Content-Type': 'application/json',
            },
            // Convert our JavaScript object to JSON string
            body: JSON.stringify({ title, description }),
        });
        
        if (!response.ok) throw new Error('Failed to create todo');
        
        // Get the newly created todo from the server's response
        const newTodo = await response.json();
        
        // Add the new todo to the beginning of our array
        // unshift() adds to the start, so new todos appear at the top
        todos.unshift(newTodo);
        
        // Update the UI to show the new todo
        renderTodos();
        updateStats();
        showNotification('Todo added successfully!');
        
        return newTodo;
    } catch (error) {
        showNotification('Failed to add todo', 'error');
        console.error('Error creating todo:', error);
        throw error; // Re-throw so the caller knows it failed
    }
}

/**
 * updateTodo: Updates an existing todo on the server
 * 
 * @param {number} id - The ID of the todo to update
 * @param {Object} updates - Object containing fields to update
 * @returns {Promise<Object>} The updated todo object
 * 
 * HTTP METHOD: PUT
 * PUT is used to update existing resources
 * 
 * PARTIAL UPDATES:
 * We only send the fields that changed, not the entire todo object.
 * The server merges our updates with the existing data.
 */
async function updateTodo(id, updates) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'PUT',  // PUT = update existing resource
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(updates),
        });
        
        if (!response.ok) throw new Error('Failed to update todo');
        
        const updatedTodo = await response.json();
        
        // Find the todo in our local array and update it
        // findIndex() returns the position of the first matching element
        const index = todos.findIndex(t => t.id === id);
        if (index !== -1) {
            todos[index] = updatedTodo;
        }
        
        renderTodos();
        updateStats();
        return updatedTodo;
    } catch (error) {
        showNotification('Failed to update todo', 'error');
        console.error('Error updating todo:', error);
        throw error;
    }
}

/**
 * deleteTodo: Removes a todo from the server
 * 
 * @param {number} id - The ID of the todo to delete
 * 
 * HTTP METHOD: DELETE
 * DELETE is used to remove resources from the server
 * 
 * ARRAY FILTERING:
 * After deleting on the server, we remove it from our local array using filter().
 * filter() creates a new array with only the items that pass the test.
 */
async function deleteTodo(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'DELETE',  // DELETE = remove resource
        });
        
        if (!response.ok) throw new Error('Failed to delete todo');
        
        // Remove the todo from our local array
        // Keep all todos except the one with the matching id
        todos = todos.filter(t => t.id !== id);
        
        renderTodos();
        updateStats();
        showNotification('Todo deleted successfully!');
    } catch (error) {
        showNotification('Failed to delete todo', 'error');
        console.error('Error deleting todo:', error);
        throw error;
    }
}

// ============================================================================
// EVENT HANDLERS
// ============================================================================

/*
 * Event handlers are functions that respond to user actions.
 * They typically:
 * 1. Prevent default browser behavior (if needed)
 * 2. Get data from the UI
 * 3. Validate the data
 * 4. Call API functions to update the server
 * 5. Update the UI
 */

/**
 * handleAddTodo: Processes the form submission to add a new todo
 * 
 * @param {Event} e - The form submission event
 * 
 * FORM HANDLING:
 * When a form is submitted, the browser normally refreshes the page.
 * We prevent this with e.preventDefault() so we can handle it with JavaScript.
 */
async function handleAddTodo(e) {
    // Prevent the form from submitting normally (which would refresh the page)
    e.preventDefault();
    
    // Get the values from the input fields and remove extra whitespace
    const title = todoTitleInput.value.trim();
    const description = todoDescriptionInput.value.trim();
    
    // Validate: make sure the title isn't empty
    if (!title) {
        showNotification('Please enter a title', 'error');
        return; // Exit early if validation fails
    }
    
    try {
        // Create the todo on the server
        await createTodo(title, description);
        
        // Clear the form inputs for the next todo
        todoTitleInput.value = '';
        todoDescriptionInput.value = '';
        
        // Put focus back on the title input for quick entry
        todoTitleInput.focus();
    } catch (error) {
        // Error already handled in createTodo, no need to do anything here
    }
}

/**
 * handleToggleComplete: Toggles a todo's completion status
 * 
 * @param {number} id - The ID of the todo to toggle
 * @param {boolean} completed - Current completion status
 * 
 * BOOLEAN LOGIC:
 * We use !completed to flip the boolean value:
 * - If completed is true, !completed is false
 * - If completed is false, !completed is true
 */
async function handleToggleComplete(id, completed) {
    try {
        // Update the todo with the opposite completion status
        await updateTodo(id, { completed: !completed });
    } catch (error) {
        // Error already handled in updateTodo
    }
}

/**
 * handleDeleteTodo: Deletes a todo after user confirmation
 * 
 * @param {number} id - The ID of the todo to delete
 * 
 * USER CONFIRMATION:
 * confirm() shows a browser dialog asking the user to confirm.
 * It returns true if they click OK, false if they click Cancel.
 * This prevents accidental deletions.
 */
async function handleDeleteTodo(id) {
    // Ask the user to confirm before deleting
    if (confirm('Are you sure you want to delete this todo?')) {
        try {
            await deleteTodo(id);
        } catch (error) {
            // Error already handled in deleteTodo
        }
    }
}

// ============================================================================
// RENDER FUNCTIONS
// ============================================================================

/*
 * Render functions update the user interface based on the current state.
 * They read data from our state variables and generate HTML to display it.
 * 
 * DOM MANIPULATION:
 * We use innerHTML to set the HTML content of elements.
 * This is simple but has security implications (see escapeHtml below).
 */

/**
 * renderTodos: Updates the todo list display
 * 
 * TEMPLATE LITERALS:
 * We use backticks (`) to create template literals, which allow:
 * - Multi-line strings
 * - Embedded expressions with ${...}
 * - Easy HTML generation
 * 
 * ARRAY METHODS:
 * - map() transforms each todo into HTML
 * - join('') combines all HTML strings into one
 */
function renderTodos() {
    // Get only the todos that match the current filter
    const filteredTodos = getFilteredTodos();
    
    // If there are no todos to show, display the empty state
    if (filteredTodos.length === 0) {
        todoList.innerHTML = '';
        emptyState.classList.add('show');
        return; // Exit early
    }
    
    // Hide the empty state since we have todos to show
    emptyState.classList.remove('show');
    
    // Generate HTML for each todo and combine them
    todoList.innerHTML = filteredTodos.map(todo => `
        <div class="todo-item ${todo.completed ? 'completed' : ''}" data-id="${todo.id}">
            <div class="todo-content">
                <input 
                    type="checkbox" 
                    class="todo-checkbox" 
                    ${todo.completed ? 'checked' : ''}
                    onchange="handleToggleComplete(${todo.id}, ${todo.completed})"
                >
                <div class="todo-text">
                    <div class="todo-title">${escapeHtml(todo.title)}</div>
                    ${todo.description ? `<div class="todo-description">${escapeHtml(todo.description)}</div>` : ''}
                </div>
            </div>
            <div class="todo-actions">
                <button class="btn-small btn-delete" onclick="handleDeleteTodo(${todo.id})">
                    Delete
                </button>
            </div>
        </div>
    `).join('');
}

/**
 * getFilteredTodos: Returns todos based on the current filter
 * 
 * @returns {Array} Filtered array of todos
 * 
 * ARRAY FILTER METHOD:
 * filter() creates a new array with only items that pass a test.
 * The test is a function that returns true/false for each item.
 * 
 * SWITCH STATEMENT:
 * A cleaner way to handle multiple conditions than if/else chains.
 */
function getFilteredTodos() {
    switch (currentFilter) {
        case 'active':
            // Return only incomplete todos
            return todos.filter(t => !t.completed);
        case 'completed':
            // Return only completed todos
            return todos.filter(t => t.completed);
        default:
            // Return all todos
            return todos;
    }
}

/**
 * updateFilterButtons: Updates the visual state of filter buttons
 * 
 * CSS CLASSES:
 * We add/remove CSS classes to change how elements look.
 * The 'active' class makes the current filter button stand out.
 */
function updateFilterButtons() {
    filterButtons.forEach(btn => {
        if (btn.dataset.filter === currentFilter) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
}

/**
 * updateStats: Updates the statistics display
 * 
 * COUNTING:
 * We count active todos by filtering for incomplete ones and checking the length.
 * This gives us a real-time count of pending tasks.
 */
function updateStats() {
    // Count how many todos are not completed
    const activeCount = todos.filter(t => !t.completed).length;
    const totalCount = todos.length;
    
    // Generate appropriate text based on the counts
    if (totalCount === 0) {
        todoCount.textContent = 'No items';
    } else if (activeCount === 0) {
        todoCount.textContent = `${totalCount} ${totalCount === 1 ? 'item' : 'items'} (all completed)`;
    } else {
        // Use singular/plural based on count
        todoCount.textContent = `${activeCount} active ${activeCount === 1 ? 'item' : 'items'}`;
    }
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/*
 * Utility functions are helper functions that perform common tasks.
 * They make our code more reusable and easier to maintain.
 */

/**
 * showNotification: Displays a temporary notification to the user
 * 
 * @param {string} message - The message to display
 * @param {string} type - The notification type ('success' or 'error')
 * 
 * CSS TRANSITIONS:
 * We add the 'show' class to trigger a CSS transition that slides the
 * notification into view. After 3 seconds, we remove it to slide it away.
 * 
 * setTimeout():
 * Executes a function after a specified delay (in milliseconds).
 * 3000ms = 3 seconds
 */
function showNotification(message, type = 'success') {
    notification.textContent = message;
    notification.className = `notification ${type} show`;
    
    // Hide the notification after 3 seconds
    setTimeout(() => {
        notification.classList.remove('show');
    }, 3000);
}

/**
 * escapeHtml: Prevents XSS (Cross-Site Scripting) attacks
 * 
 * @param {string} text - The text to escape
 * @returns {string} HTML-safe text
 * 
 * SECURITY:
 * When we insert user-provided text into HTML, we must escape special characters.
 * Otherwise, a malicious user could inject JavaScript code.
 * 
 * HOW IT WORKS:
 * 1. Create a temporary div element
 * 2. Set its textContent (which automatically escapes HTML)
 * 3. Read back the innerHTML (which gives us the escaped version)
 * 
 * Example:
 * Input:  "<script>alert('hack')</script>"
 * Output: "<script>alert('hack')</script>"
 * 
 * The browser will display the text literally instead of executing it.
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ============================================================================
// END OF FILE
// ============================================================================

// Made with Bob
