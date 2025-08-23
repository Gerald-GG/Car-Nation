# =======================================
# File: Backend/routes/countries.py
# Description: Endpoints for fetching countries and their car brands.
# Uses CarQuery API via requests.
# =======================================

from flask import Blueprint, jsonify
import requests

countries_bp = Blueprint("countries", __name__)

@countries_bp.route("/", methods=["GET"])
def get_countries():
    """
    Fetch all brands, grouped by country.
    """
    url = "https://www.carqueryapi.com/api/0.3/?cmd=getMakes"
    response = requests.get(url)
    data = response.json()

    countries = {}
    for brand in data.get("Makes", []):
        country = brand.get("make_country", "Unknown")
        if country not in countries:
            countries[country] = []
        countries[country].append({
            "make_id": brand.get("make_id"),
            "make_display": brand.get("make_display")
        })

    return jsonify(countries)
