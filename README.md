# Address Book API

A minimal **Address Book REST API** built with **FastAPI**, **Python 3**, and **SQLite**.  
This application allows users to create, update, delete, and query addresses based on geographic distance.

The project includes data validation, logging, and RESTful API design using FastAPI.

---

## Features

- Create, update, and delete addresses
- Validate address data
- Persist data using SQLite
- Search addresses within a given distance using coordinates
- Built-in Swagger documentation
- Structured and maintainable codebase
- Logging for API actions

---

## Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

---

## 📁 Project Structure

address-book-api
├── app/
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── schemas.py
│ ├── crud.py
│ ├── utils.py
│ └── logging_config.py
├── requirements.txt
└── README.md

---

## Installation & Setup

### 1. Clone the Repository
git clone https://github.com/raipyo/address-book-api.git
cd address-book-api
### 2. Create a Virtual Environment
python -m venv venv
venv\Scripts\activate
### 3. Install Dependencies
pip install -r requirements.txt
### 4. Running the Application
uvicorn app.main:app --reload
### 5. Browsing URLs
API Base URL: http://127.0.0.1:8000
Swagger Docs: http://127.0.0.1:8000/docs

---

## API Endpoints

### Create Address
    POST /addresses
    {
        "name": "My Sample Manila Name",
        "street": "111 Sample Manila Street",
        "city": "Manila",
        "latitude": 16.5995,
        "longitude": 122.9842
    }
### Update Address
    PUT /addresses/{id}
    {
        "name": "Updated Manila Name",
        "street": "222 Updated Manila Street",
        "city": "Manila City",
        "latitude": 15.6760,
        "longitude": 122.0437
    }
### Delete Address
    DELETE /addresses/{id}
### Get Nearby Addresses
    GET /addresses/nearby?lat={latNumber}&lon={lonNumber}&distance_km={distanceNumber}