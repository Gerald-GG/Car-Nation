# =======================================
# File: Backend/routes/models.py
# Description: Endpoints for fetching car models.
# Uses CarQuery API via requests.
# =======================================

from flask import Blueprint, request, jsonify
import requests

models_bp = Blueprint("models", __name__)

@models_bp.route("/", methods=["GET"])
def get_models():
    """
    Fetch models for a given brand and year.
    Example: /api/models/?brand=toyota&year=2020
    """
    brand = request.args.get("brand")
    year = request.args.get("year")

    if not brand:
        return jsonify({"error": "brand parameter is required"}), 400

    url = f"https://www.carqueryapi.com/api/0.3/?cmd=getModels&make={brand}"
    if year:
        url += f"&year={year}"

    response = requests.get(url)
    data = response.json()
    return jsonify(data.get("Models", []))
