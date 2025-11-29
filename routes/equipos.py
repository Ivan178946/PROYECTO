from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from models import db
from models.entities import Equipo, Laboratorio
from utils.forms import EquipoForm

equipos_bp = Blueprint("equipos", __name__, template_folder="../templates")

@equipos_bp.route("/")
@login_required
def list():
    equipos = Equipo.query.order_by(Equipo.codigo.asc()).all()
    labs = Laboratorio.query.all()
    return render_template("equipos_list.html", equipos=equipos, labs=labs)

@equipos_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    form = EquipoForm()
    if form.validate_on_submit():
        lab = Laboratorio.query.get(form.laboratorio_id.data)
        if not lab:
            flash("Laboratorio no encontrado.", "warning")
            return render_template("equipos_form.html", form=form)
        eq = Equipo(
            codigo=form.codigo.data.strip(),
            estado=form.estado.data,
            laboratorio_id=lab.id
        )
        db.session.add(eq)
        db.session.commit()
        flash("Equipo creado.", "success")
        return redirect(url_for("equipos.list"))
    return render_template("equipos_form.html", form=form)

@equipos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    eq = Equipo.query.get_or_404(id)
    form = EquipoForm(obj=eq)
    if form.validate_on_submit():
        lab = Laboratorio.query.get(form.laboratorio_id.data)
        if not lab:
            flash("Laboratorio no encontrado.", "warning")
            return render_template("equipos_form.html", form=form)
        eq.codigo = form.codigo.data.strip()
        eq.estado = form.estado.data
        eq.laboratorio_id = lab.id
        db.session.commit()
        flash("Equipo actualizado.", "success")
        return redirect(url_for("equipos.list"))
    return render_template("equipos_form.html", form=form)

@equipos_bp.route("/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar(id):
    eq = Equipo.query.get_or_404(id)
    db.session.delete(eq)
    db.session.commit()
    flash("Equipo eliminado.", "info")
    return redirect(url_for("equipos.list"))

@equipos_bp.route("/visual")
@login_required
def visual():
    equipos = Equipo.query.order_by(Equipo.id.asc()).all()
    return render_template("equipos_visual.html", equipos=equipos)

@equipos_bp.route("/detalle/<int:id>")
@login_required
def detalle(id):
    eq = Equipo.query.get_or_404(id)
    return render_template("equipos_detalle.html", eq=eq)