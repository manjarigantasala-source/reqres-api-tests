# Reqres API Tests 

Programming language : Python 
Testing Framework : Pytest

A API automation suite for the public **Reqres** API: <https://reqres.in>  


# Feature

CRUD Operations (GET/POST/PUT/PATCH/DELETE)
Pagination
Negative/Edge cases
Response TIme
 
Includes HTML + JUnit reports and a minimal GitHub Actions CI.


# Test Strategy & Reasoning

1. **API Client**  
   `ReqresClient` wraps base URL, headers, timeout, and common endpoints.

2. **Happy Path + Negative + Edge**  
   Each operation (GET/POST/PUT/PATCH/DELETE) includes a success path. 

3. **Pagination Semantics**  
   Verify page metadata (`page`, `per_page`) and that out-of-range pages return an empty list—important for consumers relying on paging loops.

4. **Data Validation (lightweight)**  
   Assert essential keys and types (`id`, `createdAt`/`updatedAt`, `email contains @`) rather than the entire payload—stable checks with low flakiness.

5. **Performance / Response Time (basic)**  
   A single response-time test checks that the key endpoints remain responsive under normal conditions. 

6. **Reporting & CI**  
   `pytest-html` and JUnit XML provide local and CI-friendly outputs. The GitHub Actions workflow installs deps, runs tests, and uploads the reports.


# CI config (GitHub Actions)

- Workflow file: `.github/workflows/ci.yml`
- Runs on every push / pull request
- Generates and uploads HTML + JUnit reports as an artifact

# Commands

Run all tests: pytest -q

Generate reports:
pytest -q --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml

# Creating a GitHub Repo

```bash
git init
git add .
git commit -m "Reqres API test suite"
git remote add origin https://github.com/<your-username>/reqres-api-tests.git
git branch -M main
git push -u origin main
```


