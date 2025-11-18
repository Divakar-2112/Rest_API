# Build a rest API with CRUD operations using Flask

# Description:
This code implements a simple REST API using the Flask framework in Python. The API supports CRUD (Create, Read, Update, Delete) operations for managing user data. It uses an in-memory dictionary to store user information, where each user has an ID, email, and name.


# How to Run:
1. Make sure you have Python and Flask installed. You can install Flask using pip:
   pip install Flask
2. Save the code in a file named `app.py`.
3. Run the Flask application:
   python app.py
4. The API will be accessible at `http://127.0.0.1:5000`
5. You can use tools like Postman or curl to interact with the API endpoints.
6. Example postman requests:
    - Create User: POST http://127.0.0.1:5000/users
    - Get All Users: GET http://127.0.0.1:5000/users
    - Get Single User: GET http://127.0.0.1:5000/users/<user_id>
    - Update User: PUT http://127.0.0.1:5000/users/<user_id>
    - Delete User: DELETE http://127.0.0.1:5000/users/<user_id>


# Features:
1. Create User (POST /users)
2. Get All Users (GET /users)
3. Get Single User (GET /users/<user_id>)
4. Update User (PUT /users/<user_id>)
5. Delete User (DELETE /users/<user_id>)
