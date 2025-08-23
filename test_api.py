# =======================================
# File: Backend/test_api.py
# Description: Basic tests for Flask API endpoints.
# Uses pytest + requests to verify backend responses.
# =======================================

import pytest
import requests

BASE_URL = "http://127.0.0.1:5000/api"

def test_get_brands():
    """Test /api/brands endpoint"""
    response = requests.get(f"{BASE_URL}/brands/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "make_id" in data[0]  # sanity check

def test_get_models():
    """Test /api/models endpoint with brand filter"""
    response = requests.get(f"{BASE_URL}/models/?brand=toyota&year=2020")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_countries():
    """Test /api/countries endpoint"""
    response = requests.get(f"{BASE_URL}/countries/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Japan" in data or "Germany" in data  # sanity check
