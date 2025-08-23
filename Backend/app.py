# =======================================
# File: Backend/app.py
# Description: Main Flask entry point.
# Registers blueprints for brands, models, and countries.
# =======================================

from flask import Flask
from routes.brands import brands_bp
from routes.models import models_bp
from routes.countries import countries_bp

app = Flask(__name__)

# Register Blueprints
app.register_blueprint(brands_bp, url_prefix="/api/brands")
app.register_blueprint(models_bp, url_prefix="/api/models")
app.register_blueprint(countries_bp, url_prefix="/api/countries")

if __name__ == "__main__":
    app.run(debug=True)
