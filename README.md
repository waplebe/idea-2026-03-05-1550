# Simple Task Manager API

**Description:**

This project provides a simple RESTful API for managing tasks. It includes a backend API built with FastAPI and a basic frontend using HTML, CSS, and JavaScript.  Users can create, read, update, and delete tasks.

**Why it's useful:**

This project demonstrates a full-stack web application using a modern Python framework (FastAPI) and a simple frontend. It's a good starting point for learning about RESTful API design, database interaction, and frontend development.  It's a practical example of a task management system, which is a common need for individuals and teams.

**Installation & Setup:**

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/simple-task-manager.git
    cd simple-task-manager
    ```

2.  **Set up the backend:**
    *   Create a `.env` file in the root directory and populate it with the following environment variables (replace with your actual values):
        ```
        DATABASE_URL=sqlite:///tasks.db
        ```
    *   Run the backend server:
        ```bash
        uvicorn app:app --reload
        ```

3.  **Set up the frontend:**
    *   Open `frontend/index.html` in your web browser.

**API Endpoints:**

*   `GET /tasks`: Retrieves all tasks.
*   `POST /tasks`: Creates a new task.  Request body should be a JSON object with `title` and `description` fields.
*   `GET /tasks/{task_id}`: Retrieves a specific task by ID.
*   `PUT /tasks/{task_id}`: Updates a specific task by ID. Request body should be a JSON object with `title` and `description` fields.
*   `DELETE /tasks/{task_id}`: Deletes a specific task by ID.

**Example Usage:**

*   **Create a task:**
    `POST /tasks`
    Request Body:
    ```json
    {
      "title": "Grocery Shopping",
      "description": "Buy milk, eggs, and bread"
    }
    ```
    Response:
    ```json
    {
      "id": 1,
      "title": "Grocery Shopping",
      "description": "Buy milk, eggs, and bread"
    }
    ```

*   **Get all tasks:**
    `GET /tasks`
    Response:
    ```json
    [
      {
        "id": 1,
        "title": "Grocery Shopping",
        "description": "Buy milk, eggs, and bread"
      }
    ]
    ```

**Testing:**

*   **Unit Tests:**  Added unit tests for the FastAPI endpoints to ensure they function correctly.
*   **Integration Tests:**  Added basic integration tests to verify the interaction between the frontend and backend.

**Improvements:**

*   **Error Handling:** Improved error handling in the backend to provide more informative error messages to the frontend.
*   **Data Validation:** Added data validation to the `create_task` endpoint to ensure that the request body contains the required fields.
*   **Frontend Enhancements:** Added a button to add new tasks to the task list.
*   **Clearer Documentation:** Updated the README file to provide more detailed instructions and examples.

**License:**

MIT License