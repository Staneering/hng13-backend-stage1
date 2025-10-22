
---

## 🧠 String Analyzer Service

A RESTful API service that analyzes strings and stores their computed properties.
Built with **Django REST Framework**, deployed on **Railway**.

---

### 🚀 Features

* Analyze strings for:

  * Length
  * Vowel count
  * Consonant count
  * Palindrome status
  * Character frequency
* Prevents duplicate submissions
* Stores analyzed strings with timestamps
* Returns JSON responses with appropriate HTTP status codes
* Production-ready deployment using Gunicorn and environment variables

---

### 📁 Project Structure

```
string_analyzer_api/
│
├── manage.py
├── Procfile
├── requirements.txt
├── .env                # Environment variables (excluded from Git)
│
├── string_analyzer_api/ # Project config
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── analyzer/           # App module
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── urls.py
    ├── views.py
    └── tests.py
```

---

### ⚙️ Setup Instructions

#### 1️⃣ Clone Repository

```bash
git clone https://github.com/<your-username>/string-analyzer-api.git
cd string-analyzer-api
```

#### 2️⃣ Create and Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
```

#### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4️⃣ Setup Environment Variables

Create a `.env` file at the root:

```
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
```

> ⚠️ Don’t commit `.env` to GitHub — it’s added to `.gitignore`.

---

### 🧩 Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### ▶️ Run Locally

```bash
python manage.py runserver
```

Then visit:

```
http://127.0.0.1:8000/api/strings/
```

---

### 🔥 API Endpoints

| Method   | Endpoint                | Description                             | Response         |
| :------- | :---------------------- | :-------------------------------------- | :--------------- |
| `POST`   | `/api/strings/`         | Analyze a new string                    | `201 Created`    |
| `GET`    | `/api/strings/`         | Get all analyzed strings                | `200 OK`         |
| `GET`    | `/api/strings/{value}/` | Retrieve analysis for a specific string | `200 OK`         |
| `DELETE` | `/api/strings/{value}/` | Delete a string record                  | `204 No Content` |

---

### 🧪 Sample Request

**POST /api/strings/**

```json
{
  "value": "madam"
}
```

**Response:**

```json
{
  "value": "madam",
  "length": 5,
  "vowel_count": 2,
  "consonant_count": 3,
  "is_palindrome": true,
  "char_frequency": {
    "m": 2,
    "a": 2,
    "d": 1
  },
  "created_at": "2025-10-22T20:30:00Z"
}
```

---

### ⚠️ Error Handling

| Error Type       | HTTP Code                   | Description             |
| ---------------- | --------------------------- | ----------------------- |
| Duplicate String | `409 Conflict`              | String already analyzed |
| Invalid Input    | `422 Unprocessable Entity`  | NLP or parsing issue    |
| Server Error     | `500 Internal Server Error` | Unexpected exception    |

---

### 🧰 Deployment (Railway)

1. Ensure `requirements.txt` and `Procfile` exist at root.
2. Push code to GitHub.
3. Connect repo to Railway.
4. Set environment variables (`SECRET_KEY`, `DEBUG`, `DATABASE_URL`).
5. Railway auto-builds and starts the app.

> Example `Procfile`:

```
web: gunicorn string_analyzer_api.wsgi
```

✅ Live demo URL (after deployment):

```
https://string-analyzer.up.railway.app/api/strings/
```

---

### 📜 License

This project is open source under the **MIT License**.

---

