# URL Shortener Project - Midterm

## 1. API Test Coverage Table

| API Endpoint / Feature       | Implemented & Tested By |
|------------------------------|-------------------------|
| **POST /urls** (Create)      | Student 1               |
| **GET /u/{code}** (Redirect) | Student 1               |
| **GET /urls** (List All)     | Student 2               |
| **DELETE /urls/{code}** | Student 2               |

## 2. Code Generation Method
- [x] **1. Random Generation**
- [ ] 2. ID Base62
- [ ] 3. Hash-based

## 3. Bonus User Story: TTL
- [x] **TTL Feature Implemented**
- **ENV variable:** `APP_TTL_MINUTES=24`
- **Location:** `app/services/url_service.py` -> `cleanup_expired_links()`
- **Trigger:** Run `python cleanup_script.py`

## 4. Postman Collection
Screenshots and JSON collection are located in `/postman` directory.