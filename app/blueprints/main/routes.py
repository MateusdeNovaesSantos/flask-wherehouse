from flask import Blueprint, render_template, request
from flask_login import login_required

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
@login_required
def index():
    navegador = request.headers.get("User-Agent")
    ip = request.remote_addr
    
    return render_template("main/index.html", navegador=navegador, ip=ip)