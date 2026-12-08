import os

import pytest
from dotenv import load_dotenv


load_dotenv()

@pytest.fixture(scope="session")
def app_base_url():
    base_url = os.getenv("BASE_URL")
    
    if not base_url:
        pytest.fail("BASE_URL is missing for .env files")
        
    return base_url.rstrip("/")