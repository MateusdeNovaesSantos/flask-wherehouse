from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from flask_login import logout_user, current_user, login_required, login_user
from app.models.user import User
from app.extensions import db

auth_bp = Blueprint("auth", __name__, url_prefix="/")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")
        
        if name == None:
            flash("Missing username", "warning")
            return redirect(url_for("auth.register"))
        
        if password == None:
            flash("Missing password", "warning")
            return redirect(url_for("auth.register"))
        
        if User.query.filter_by(name=name).first():
            flash("This user name is alreary in use. Please change", "warning")
            return redirect(url_for("auth.register"))
        
        new_user = User(name=name)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration completed successfully", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name") or "Desconhecido"
        password = request.form.get("password")
        
        if User.query.filter_by(name=name).first() and User.check_password(password):
            login_user()
            flash("Login successful", "success")
            return redirect(url_for("main.index"))
        else:
            flash("Wrong username or password", "warning")
            return redirect(url_for("auth.login"))
        
    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    session.pop("user_data", None)
    return redirect(url_for("auth.login"))