#  Blogify

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=JSON%20web%20tokens)

**A modern, secure, and scalable RESTful API for blogging platform built with FastAPI**

[Features](#-features) • [Installation](#-installation) • [API Docs](#-api-documentation) • [Deployment](#-deployment)

</div>

---

##  Features

-  **User Authentication & Authorization** - Secure JWT-based authentication
-  **OAuth2 Integration** - Industry-standard OAuth2 implementation
-  **CRUD Operations** - Complete blog and user management
-  **Repository Pattern** - Clean, maintainable code architecture
-  **Password Hashing** - Bcrypt encryption for user passwords
-  **SQLAlchemy ORM** - Powerful database operations
-  **Automatic API Documentation** - Interactive Swagger UI and ReDoc
-  **Input Validation** - Pydantic models for data validation
-  **RESTful Design** - Following REST API best practices

##  Tech Stack

- **Framework:** FastAPI
- **Database:** SQLite (easily switchable to PostgreSQL/MySQL)
- **ORM:** SQLAlchemy
- **Authentication:** JWT (JSON Web Tokens)
- **Password Hashing:** Passlib with Bcrypt
- **Validation:** Pydantic
- **API Documentation:** Swagger UI / ReDoc (Auto-generated)

##  Project Structure

```
FastAPI-RestAPI/
│
├── blog/
│   ├── repository/          # Data access layer
│   │   ├── blog.py         # Blog CRUD operations
│   │   └── user.py         # User CRUD operations
│   │
│   └── routers/            # API route handlers
│       ├── __init__.py
│       ├── authentication.py  # Login & token endpoints
│       ├── blog.py           # Blog endpoints
│       └── user.py           # User endpoints
│
├── database.py             # Database configuration
├── hashing.py             # Password hashing utilities
├── JWTToken.py            # JWT token creation & validation
├── main.py                # Application entry point
├── models.py              # SQLAlchemy database models
├── oauth2.py              # OAuth2 authentication scheme
├── schemas.py             # Pydantic schemas
├── requirements.txt       # Python dependencies
└── README.md             # You're here!
```

##  Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/FastAPI-RestAPI.git
   cd FastAPI-RestAPI
   ```

2. **Create virtual environment**
   ```bash
   python -m venv blog-venv
   ```

3. **Activate virtual environment**
   
   - Windows:
     ```bash
     blog-venv\Scripts\activate
     ```
   
   - macOS/Linux:
     ```bash
     source blog-venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

6. **Access the API**
   - API: http://127.0.0.1:8000
   - Interactive Docs (Swagger): http://127.0.0.1:8000/docs
   - Alternative Docs (ReDoc): http://127.0.0.1:8000/redoc

##  API Documentation

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/login` | User login & JWT token generation |

### User Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/user` | Create new user |
| GET | `/user/{id}` | Get user by ID |

### Blog Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/blog` | Get all blogs |
| POST | `/blog` | Create new blog (Auth required) |
| GET | `/blog/{id}` | Get blog by ID |
| PUT | `/blog/{id}` | Update blog (Auth required) |
| DELETE | `/blog/{id}` | Delete blog (Auth required) |

### Sample Request

**Create a new blog:**
```bash
curl -X POST "http://127.0.0.1:8000/blog" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Blog",
    "body": "This is an amazing blog post!"
  }'
```

##  Authentication

This API uses **JWT (JSON Web Tokens)** for authentication. To access protected endpoints:

1. Register a new user via `/user` endpoint
2. Login via `/login` endpoint to receive a JWT token
3. Include the token in the `Authorization` header:
   ```
   Authorization: Bearer YOUR_JWT_TOKEN
   ```

##  Deployment

### Deploy on Render/Railway/Fly.io

1. **Create `Procfile`** (for some platforms):
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. **Update `requirements.txt`** to include:
   ```
   fastapi
   uvicorn[standard]
   sqlalchemy
   passlib[bcrypt]
   python-jose[cryptography]
   python-multipart
   ```

3. **Environment Variables** to set:
   - `DATABASE_URL` - Your database connection string
   - `SECRET_KEY` - JWT secret key (generate a secure one)
   - `ALGORITHM` - JWT algorithm (e.g., HS256)

### Deploy on AWS/GCP/Azure

- Package as Docker container
- Use managed database service (RDS, Cloud SQL, etc.)
- Set up load balancer and auto-scaling

##  Configuration

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./blog.db
```

##  Testing

```bash
# Run tests (if you add pytest)
pytest

# Run with coverage
pytest --cov=.
```

##  Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

##  License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

##  Author

**Your Name**
- GitHub: [@Sujit_Kale](https://github.com/KaleSujit9011)
- LinkedIn: [Sujit_Kale](https://linkedin.com/in/sujitkale)

##  Acknowledgments

- FastAPI documentation and community
- SQLAlchemy team
- youtube(concepts)

---

<div align="center">

**If you found this project helpful, please give it a star ⭐!**

Made with ❤️ using FastAPI

</div>
