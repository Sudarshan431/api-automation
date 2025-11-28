import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    """
    Base URL for the API under test.
    Using reqres.in which is a public dummy API.
    """
    return "https://reqres.in/api"

@pytest.fixture(scope="session")
def http_client():
    """
    Simple HTTP client wrapper using requests.Session.
    Re-used across tests for efficiency.
    """
    session = requests.Session()
    # You can add default headers here if needed
    # session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()
