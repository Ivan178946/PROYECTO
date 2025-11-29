from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from models import db
from models.entities import User, Role
from utils.forms import LoginForm, RegisterForm
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__, template_folder="../templates")

def ensure_roles():
    for r in ["admin", "tecnico", "usuario"]:
        if not Role.query.filter_by(nombre=r).first():
            db.session.add(Role(nombre=r, descripcion=f"Rol {r}"))
    db.session.commit()

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    ensure_roles()
    form = LoginForm()
    if form.validate_on_submit():
        u = User.query.filter_by(email=form.email.data.strip()).first()
        if u and check_password_hash(u.password_hash, form.password.data):
            login_user(u)
            flash("Bienvenido.", "success")
            return redirect(url_for("index"))
        flash("Credenciales inválidas.", "danger")
    return render_template("auth_login.html", form=form)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    ensure_roles()
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data.strip()).first():
            flash("Email ya registrado.", "warning")
        else:
            role = Role.query.filter_by(nombre=form.role.data).first()
            u = User(
                nombre=form.nombre.data.strip(),
                email=form.email.data.strip(),
                password_hash=generate_password_hash(form.password.data),
                role=role
            )
            db.session.add(u)
            db.session.commit()
            flash("Usuario creado. Inicia sesión.", "success")
            return redirect(url_for("auth.login"))
    return render_template("auth_register.html", form=form)

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("auth.login"))