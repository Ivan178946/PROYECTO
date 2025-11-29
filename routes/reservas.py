from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.entities import Reserva, Laboratorio
from utils.forms import ReservaForm

reservas_bp = Blueprint("reservas", __name__, template_folder="../templates")

@reservas_bp.route("/")
@login_required
def list():
    reservas = Reserva.query.order_by(Reserva.fecha_inicio.desc()).all()
    labs = Laboratorio.query.all()
    return render_template("reservas_list.html", reservas=reservas, labs=labs)

@reservas_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    form = ReservaForm()
    if form.validate_on_submit():
        lab = Laboratorio.query.get(form.laboratorio_id.data)
        if not lab:
            flash("Laboratorio no encontrado.", "warning")
            return render_template("reservas_form.html", form=form)
        if form.fecha_fin.data <= form.fecha_inicio.data:
            flash("La fecha fin debe ser posterior al inicio.", "warning")
            return render_template("reservas_form.html", form=form)
        r = Reserva(
            laboratorio_id=lab.id,
            usuario_id=current_user.id,
            fecha_inicio=form.fecha_inicio.data,
            fecha_fin=form.fecha_fin.data,
            motivo=form.motivo.data or ""
        )
        db.session.add(r)
        db.session.commit()
        flash("Reserva creada.", "success")
        return redirect(url_for("reservas.list"))
    return render_template("reservas_form.html", form=form)

@reservas_bp.route("/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar(id):
    r = Reserva.query.get_or_404(id)
    db.session.delete(r)
    db.session.commit()
    flash("Reserva eliminada.", "info")
    return redirect(url_for("reservas.list"))