# =======================================
# File: Backend/services/carquery.py
# Description: Service layer for interacting with CarQuery API.
# Wraps API calls so routes don’t directly depend on requests.
# =======================================

import requests

BASE_URL = "https://www.carqueryapi.com/api/0.3/"

def get_makes():
    """Fetch all car makes (brands)."""
    url = f"{BASE_URL}?cmd=getMakes"
    response = requests.get(url)
    return response.json().get("Makes", [])

def get_models(make, year=None):
    """Fetch car models for a specific make and optional year."""
    url = f"{BASE_URL}?cmd=getModels&make={make}"
    if year:
        url += f"&year={year}"
    response = requests.get(url)
    return response.json().get("Models", [])

def get_trims(make, model):
    """Fetch detailed trims for a given make and model."""
    url = f"{BASE_URL}?cmd=getTrims&make={make}&model={model}"
    response = requests.get(url)
    return response.json().get("Trims", [])
