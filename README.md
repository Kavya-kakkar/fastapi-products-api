# 🚀 FastAPI Products API

A production-ready backend API built using **FastAPI** and **SQLAlchemy**, supporting product management with cursor-based pagination and PostgreSQL integration.

---

## 📌 Features

* ✅ Create Products (POST API)
* ✅ Retrieve Products (GET API)
* ✅ Cursor-based Pagination
* ✅ Category-based Filtering
* ✅ PostgreSQL / SQLite Support
* ✅ Clean Project Structure
* ✅ Auto-generated API Docs (Swagger & OpenAPI)

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI
* **Database ORM:** SQLAlchemy
* **Database:** PostgreSQL / SQLite
* **Server:** Uvicorn
* **Environment Management:** python-dotenv

---

## 📂 Project Structure

```
backend/
│
├── app/
│   ├── main.py          # Entry point
│   ├── models.py        # Database models
│   ├── schemas.py       # Pydantic schemas
│   ├── database.py      # DB connection
│   ├── routes/          # API routes
│
├── .env                 # Environment variables
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-products-api.git
cd fastapi-products-api
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create a `.env` file:

```
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
```

---

### 5️⃣ Run the server

```bash
uvicorn app.main:app --reload
```

---

## 🌐 API Endpoints

### 🔹 Create Product

**POST** `/products`

```json
{
  "name": "Apple",
  "category": "Fruits",
  "price": 100
}
```

---

### 🔹 Get Products

**GET** `/products`

#### Query Params:

| Param             | Type     | Description        |
| ----------------- | -------- | ------------------ |
| limit             | int      | Number of records  |
| cursor_created_at | datetime | Cursor timestamp   |
| cursor_id         | int      | Cursor ID          |
| category          | string   | Filter by category |

---

## 📄 API Documentation

Once server is running:

* Swagger UI:
  http://127.0.0.1:8000/docs

* OpenAPI Schema:
  http://127.0.0.1:8000/openapi.json

---

## 🧠 Pagination Logic

This API uses **cursor-based pagination**, which is more efficient than offset pagination.

* First request → no cursor → returns initial data
* Next request → pass last item's `created_at` and `id`
* Returns next set of records

---

## 🚀 Deployment

This project can be deployed on:

* Render[https://fastapi-products-api.onrender.com/docs]
* Railway
* Docker (recommended for production)

### Example Start Command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 10000
```

---

## 🔐 Best Practices

* Do NOT commit `.env` file
* Use PostgreSQL in production
* Add authentication (JWT) for secure APIs
* Use Alembic for migrations

---

## 📈 Future Improvements

* 🔹 JWT Authentication
* 🔹 Role-based access
* 🔹 Unit & Integration Tests
* 🔹 Docker support
* 🔹 CI/CD pipeline

---

## 👩‍💻 Author

**Kavya**
Aspiring Backend Developer 🚀

---

## ⭐ Contributing

Contributions are welcome!
Feel free to fork the repo and submit a PR.

---

## 📜 License

This project is open-source and available under the MIT License.
