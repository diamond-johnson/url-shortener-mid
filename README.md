# Midterm Final Checklist

This README **must remain in your repository** and **must be fully completed** before submitting the midterm.

## 1. API Test Coverage Table

Fill in the second column with the **name of the student** who implemented and tested each API.

| API Endpoint / Feature       | Implemented & Tested By (Student Name) |
|------------------------------|----------------------------------------|
| **POST /urls** (Create)      | [Student 1 Name]                       |
| **GET /u/{code}** (Redirect) | [Student 1 Name]                       |
| **GET /urls** (List All)     | [Student 2 Name]                       |
| **DELETE /urls/{code}** | [Student 2 Name]                       |

## 2. Code Generation Method (Section 6.4)

Check the method you used to generate the short code:

- [x] **1. Random Generation**
- [ ] **2. ID Base62 Conversion**
- [ ] **3. Hash-based Generation**

*(Only select the one you actually implemented.)*

## 3. Bonus User Story: TTL (Expiration Time for Shortened Links)

If you implemented the bonus user story, mark the box and complete the required details.

- [x] **TTL Feature Implemented**

**If checked, fill in the following information:**

- **ENV variable or config key used:**
  `APP_TTL_MINUTES=24`

- **Location of TTL Logic (File + Function):**
  File: `app/services/url_service.py`
  Function: `cleanup_expired_links()`

- **How TTL cleanup is triggered:**
  You must write a Command that removes expired links.
  
  **Command execution method:**
  ```bash
  python cleanup_script.py