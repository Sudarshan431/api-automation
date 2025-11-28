# API Automation Framework (Python + Pytest)

This project is a simple, extensible **API test automation framework** built using:

- **Python**
- **Pytest**
- **Requests**
- **pytest-html** (for HTML test reports)

It tests the public dummy REST API **[Reqres](https://reqres.in/)** and demonstrates:
- Automation of **GET, POST, PUT, DELETE** requests
- **Positive & negative** test scenarios
- Use of **Pytest fixtures** and **parametrization**
- Generation of **HTML reports** for test runs

---

## 📁 Project Structure

```text
api-automation/
├── pages/                 # (Optional) reserved for UI/Page Objects if extended later
├── tests/
│   ├── __init__.py        # Makes 'tests' a Python package
│   ├── conftest.py        # Shared fixtures (base_url, http_client)
│   └── test_users_api.py  # All API test cases for Reqres
├── requirements.txt       # Python dependencies
├── pytest.ini             # Pytest configuration
└── README.md              # Project documentation
