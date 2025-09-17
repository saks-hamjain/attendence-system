# Attendance System Backend

## Features
- FastAPI async REST API
- JWT + TOTP (2FA) authentication
- PostgreSQL (SQLAlchemy ORM)
- Redis for attendance correction window
- Modular routes/services/utils
- ML pipeline integration (MTCNN, ArcFace, FAISS)
- Secure password hashing (Argon2), AES-256 for sensitive fields
- Audit logs, role-based access control

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set environment variables (see `.env`)
3. Run the server:
   ```bash
   uvicorn backend.main:app --reload
   ```

## Testing
```bash
pytest
```
