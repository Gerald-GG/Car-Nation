# =======================================
# File: Backend/routes/brands.py
# Description: Endpoints for fetching car brands (makes).
# Uses CarQuery API via requests.
# =======================================

from flask import Blueprint, jsonify
import requests

brands_bp = Blueprint("brands", __name__)

@brands_bp.route("/", methods=["GET"])
def get_brands():
    """
    Fetch all car brands from CarQuery API.
    """
    url = "https://www.carqueryapi.com/api/0.3/?cmd=getMakes"
    response = requests.get(url)
    data = response.json()
    return jsonify(data.get("Makes", []))
