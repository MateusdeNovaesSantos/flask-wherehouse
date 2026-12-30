from flask import render_template, Blueprint
from flask_login import login_required

inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")

@inventory_bp.route("/")
@login_required
def dashboard():
    return render_template("inventory/dashboard.html")