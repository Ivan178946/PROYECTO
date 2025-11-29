from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from models import db
from models.entities import Laboratorio
from utils.forms import LaboratorioForm

labs_bp = Blueprint("labs", __name__, template_folder="../templates")

@labs_bp.route("/")
@login_required
def list():
    labs = Laboratorio.query.order_by(Laboratorio.nombre.asc()).all()
    return render_template("labs_list.html", labs=labs)

@labs_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    form = LaboratorioForm()
    if form.validate_on_submit():
        lab = Laboratorio(
            nombre=form.nombre.data.strip(),
            ubicacion=form.ubicacion.data.strip(),
            capacidad=form.capacidad.data or 0
        )
        db.session.add(lab)
        db.session.commit()
        flash("Laboratorio creado.", "success")
        return redirect(url_for("labs.list"))
    return render_template("labs_form.html", form=form)

@labs_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    lab = Laboratorio.query.get_or_404(id)
    form = LaboratorioForm(obj=lab)
    if form.validate_on_submit():
        lab.nombre = form.nombre.data.strip()
        lab.ubicacion = form.ubicacion.data.strip()
        lab.capacidad = form.capacidad.data or 0
        db.session.commit()
        flash("Laboratorio actualizado.", "success")
        return redirect(url_for("labs.list"))
    return render_template("labs_form.html", form=form)

@labs_bp.route("/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar(id):
    lab = Laboratorio.query.get_or_404(id)
    db.session.delete(lab)
    db.session.commit()
    flash("Laboratorio eliminado.", "info")
    return redirect(url_for("labs.list"))