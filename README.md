---

# **Wiremit Forex Rate Aggregator API**

This is a Django REST API that aggregates live forex rates from multiple external APIs, calculates an average with a markup, stores historical rates, and secures access with JWT authentication.

---

## **Features**

* User registration and JWT authentication
* Fetch live GBP and ZAR rates from three public APIs
* Average rates with a fixed markup of 0.10
* Store all retrieved rates in the database for historical access
* Secure endpoints using JWT authentication
* Easy testing with included Postman collection & environment

---

## **Installation & Setup**

### 1. Clone the repository

```bash
git clone https://github.com/hustlermt/wiremit-backend-forex-api.git
cd wiremit-backend-forex-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. API Keys Setup

Open `dashboard/utils.py` .
I used OS environment variables instead of hardcoding the API keys when working offline.
The API are in the open deliberately:

```python
FIXER_IO_KEY = "c4195425916863a86cf6ed01a14ab119"
EXCHANGERATES_DATA_KEY = "WWvv0Qe4saMijOLKDnVZ0ziXlczhCisX"
#FIXER_IO_KEY = os.getenv("FIXER_IO_KEY")
#EXCHANGERATES_DATA_KEY = os.getenv("EXCHANGERATES_DATA_KEY")
```

Then set the keys in your OS environment:

```bash
# Windows
setx FIXER_IO_KEY "your_fixer_key_here"
setx EXCHANGERATES_DATA_KEY "your_exchangerates_data_key_here"

# macOS/Linux
export FIXER_IO_KEY="your_fixer_key_here"
export EXCHANGERATES_DATA_KEY="your_exchangerates_data_key_here"
```

### 6. Run the development server

```bash
python manage.py runserver
```

The API will be live at:

```
http://127.0.0.1:8000
```

---

## **Available Endpoints**

| Method | Endpoint                 | Description                                 | Auth Required |
| ------ | ------------------------ | ------------------------------------------- | ------------- |
| POST   | `/api/signup/`           | Create a new user account                   | No            |
| POST   | `/api/login/`            | Login & get JWT tokens                      | No            |
| GET    | `/api/rates/`            | Fetch, average, store & return latest rates | Yes           |
| GET    | `/api/rates/{currency}/` | Get latest stored rate for specific pair    | Yes           |
| GET    | `/api/historical/rates/` | Get all historical stored rates             | Yes           |

---

## **Testing with Postman**

A Postman **collection** and **environment** are provided in the `/postman` folder.

1. **Import** the environment JSON into Postman
2. **Import** the collection JSON into Postman
3. Select the imported environment in Postman before making requests
4. Run **Signup** request to create a new user
5. Run **Login** request — this will automatically set the `accessToken` variable
6. Use the protected endpoints (`/rates`, `/rates/{currency}`, `/historical/rates`) — they already use `{{accessToken}}` in the Authorization header

---

## **Token Expiry Note**

Access tokens expire after a short time.
If you see:

```json
{
  "detail": "Given token not valid for any token type",
  "code": "token_not_valid"
}
```

→ Simply **re-run the Login request** in Postman to generate a new token. The environment will auto-update the `accessToken`.

---

## **Troubleshooting**

### **1. Token Expiry**

* Problem:

  ```
  "detail": "Given token not valid for any token type"
  ```
* Solution: Run `/api/login/` again in Postman to refresh your access token.

### **2. APPEND\_SLASH Error**

* Problem:

  ```
  You called this URL via POST, but the URL doesn't end in a slash...
  ```
* Cause: Django's `APPEND_SLASH=True` tries to redirect but loses POST data.
* Solution: Always include a **trailing slash** in your endpoint URLs:
  ✅ `http://127.0.0.1:8000/api/signup/`
  ❌ `http://127.0.0.1:8000/api/signup`

