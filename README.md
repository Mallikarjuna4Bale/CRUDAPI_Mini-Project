# Product CRUD API

A FastAPI-based REST API for managing products with MongoDB as the database. This application provides complete CRUD (Create, Read, Update, Delete) operations for product management.

## Overview

This project implements a simple yet functional product management system using:
- **FastAPI**: Modern, fast web framework for building APIs
- **MongoDB**: NoSQL database for storing product data
- **PyMongo**: Python driver for MongoDB

## Features

- ✅ **Create**: Add new products to the database
- ✅ **Read**: Retrieve products by ID
- ✅ **Update**: Modify existing products
- ✅ **Delete**: Remove products from the database
- ✅ Error handling and validation
- ✅ MongoDB ObjectId support

## Architecture

### Classes

#### `MongoConnection`
Manages the MongoDB connection lifecycle.
- `__init__()`: Initializes the connection object
- `connect()`: Establishes connection to MongoDB at `mongodb://localhost:27017`
- `close()`: Closes the MongoDB connection

#### `MongoCRUD`
Handles all database operations for a specific MongoDB collection.
- `__init__(db_name, collection)`: Initialize with database and collection names
- `find_one(query)`: Find a single document matching the query
- `insert_one(data)`: Insert a new document
- `update_one(query, update)`: Update a document
- `delete_one(query)`: Delete a document

## API Endpoints

### 1. Get Product
```http
GET /products/{customer_id}
```
Retrieves a product by its ID.

**Parameters:**
- `customer_id` (path): MongoDB ObjectId of the product

**Response:**
- Success: Returns the product object with `_id` as string
- Error: Returns error message or "Product not found"

**Example:**
```bash
curl http://localhost:8000/products/507f1f77bcf86cd799439011
```

### 2. Create Product
```http
POST /product
```
Adds a new product to the database.

**Request Body:**
```json
{
  "name": "Product Name",
  "price": 99.99,
  "description": "Product description"
}
```

**Response:**
- Success: Returns confirmation message with the new product's ID
- Error: Returns error message

**Example:**
```bash
curl -X POST http://localhost:8000/product \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "price": 999.99}'
```

### 3. Update Product
```http
PUT /products/{customer_id}
```
Updates an existing product by its ID.

**Parameters:**
- `customer_id` (path): MongoDB ObjectId of the product

**Request Body:**
```json
{
  "name": "Updated Product Name",
  "price": 149.99
}
```

**Response:**
- Success: Returns success message if product was updated
- Error: Returns error message or "Product not found"

**Example:**
```bash
curl -X PUT http://localhost:8000/products/507f1f77bcf86cd799439011 \
  -H "Content-Type: application/json" \
  -d '{"price": 1299.99}'
```

### 4. Delete Product
```http
DELETE /products/{customer_id}
```
Deletes a product by its ID.

**Parameters:**
- `customer_id` (path): MongoDB ObjectId of the product

**Response:**
- Success: Returns success message if product was deleted
- Error: Returns error message or "Product not found"

**Example:**
```bash
curl -X DELETE http://localhost:8000/products/507f1f77bcf86cd799439011
```

## Requirements

- Python 3.7+
- FastAPI
- PyMongo
- Uvicorn (for running the server)

See `requirements.txt` for all dependencies.

## Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

2. Ensure MongoDB is running on `localhost:27017`

## Running the Application

Start the FastAPI development server:
```bash
fastapi dev crudapi_mp.py
```

The API will be available at `http://localhost:8000`

### Interactive API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Database Configuration

- **MongoDB URL**: `mongodb://localhost:27017`
- **Database Name**: `Arjun`
- **Collection Name**: `Products`

To modify the database or collection, update the parameters in the `MongoCRUD` initialization within each endpoint.

## Error Handling

The API includes error handling for:
- Invalid MongoDB ObjectId formats
- Missing products
- MongoDB connection errors
- General exceptions

All errors are returned as JSON responses with descriptive error messages.

## Notes

- The application connects to MongoDB for each request and closes the connection afterward
- Product IDs are stored as MongoDB ObjectIds and converted to strings in responses
- Invalid ObjectId formats return a specific error message
- The database operations use MongoDB's update operator `$set` for partial updates

## Future Enhancements

- Connection pooling for improved performance
- Authentication and authorization
- Request validation with Pydantic models
- Pagination for list operations
- Additional filtering and search capabilities
