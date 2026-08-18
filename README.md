FastAPI CRUD Practice 🚀

A simple CRUD practice project built with FastAPI and Python.

This project was created to practice the basic concepts of FastAPI, including creating API endpoints and performing CRUD operations on a simple Python list.

🛠️ Technologies

* Python
* FastAPI
* FastAPI Offline

📌 Features

The API currently supports:

* 👋 Welcome endpoint
* 📖 Read items
* ➕ Add a new item
* ✏️ Update an existing item
* 🗑️ Delete an item

📂 Project Structure

FastAPI-CRUD/
│
├── main.py
└── README.md

🚀 How to Run

First, install the required packages:

pip install fastapi fastapi-offline uvicorn

Then run the application:

uvicorn main:app --reload

The API will be available at:

http://127.0.0.1:8000

🔗 API Endpoints

Welcome

GET /welcome/

Returns a simple welcome message.

Read Items

GET /read_items/

Returns all items in the list.

Add Item

GET /additem/{new_item}

Adds a new integer to the list.

Example:

/additem/50

Update Item

GET /put/{old_item}/{new_item}

Finds an existing item and replaces it with a new value.

Example:

/put/32/100

Delete Item

GET /delete/{item}

Removes an item from the list.

Example:

/delete/100

📚 What I Practiced

Through this project, I practiced:

* Creating a FastAPI application
* Creating API routes
* Using path parameters
* Working with HTTP endpoints
* Implementing basic CRUD logic
* Handling missing items
* Running an API with Uvicorn

👩‍💻 Author

Niloo

This project is part of my Python & FastAPI learning journey.
