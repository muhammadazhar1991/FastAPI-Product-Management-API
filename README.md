# FastAPI Product Management API

A RESTful CRUD API built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL** to manage product records. Developed as a hands-on learning project implementing backend routing, Pydantic data validation, and relational database integration.

## Tech Stack

- **Framework:** FastAPI
- **Server:** Uvicorn
- **ORM:** SQLAlchemy
- **Database:** PostgreSQL (`psycopg2` driver)
- **Validation:** Pydantic

## Project Structure

```text
pythonwithfastapi/
├── .gitignore            # Git ignore rules
├── results/              # Contain results screenshots
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
├── main.py               # FastAPI application and CRUD endpoints        
└── utils/
    ├── __init__.py
    ├── models.py         #Configuring pydantic model  
    ├── database.py       # SQLAlchemy engine and session configuration
    └── database_model.py # SQLAlchemy ORM models and schemas
```

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/home` | Health/welcome check |
| `GET` | `/products` | Retrieve all products |
| `GET` | `/products/{id}` | Retrieve a single product by ID |
| `POST` | `/products` | Create a new product |
| `PUT` | `/products/{id}` | Update an existing product by ID |
| `DELETE` | `/products/{id}` | Delete a product by ID |

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/muhammadazhar1991/FastAPI-Product-Management-API.git
   cd Python-FASTAPI
   ```

2. **Create and activate a virtual environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   python -m pip install -r requirements.txt
   ```

4. **Configure crediantials in database.py**
    Update DB_URL with your PostgreSQL credentials:
   ```env
   DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/your_db_name
   ```

5. **Run the development server**
   ```powershell
   python -m uvicorn main:app --reload
   ```

6. **Run the frontend**
   ```powershell
   npm start   #to launch the frontend
   npm install #in case if npm isnot installed
   ```

## Interactive API Docs

Once the server is running, open your browser to test the endpoints interactively:
- **Swagger UI:** `http://127.0.0.1:8000/docs`
