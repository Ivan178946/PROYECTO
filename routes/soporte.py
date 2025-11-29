from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.entities import Solicitud, Equipo, TipoError
from utils.forms import SolicitudForm

soporte_bp = Blueprint("soporte", __name__, template_folder="../templates")

@soporte_bp.route("/")
@login_required
def list():
    solicitudes = Solicitud.query.order_by(Solicitud.fecha.desc()).all()
    tipos = TipoError.query.all()
    equipos = Equipo.query.all()
    return render_template("soporte_list.html", solicitudes=solicitudes, tipos=tipos, equipos=equipos)

@soporte_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    form = SolicitudForm()
    if form.validate_on_submit():
        equipo_id = form.equipo_id.data
        equipo = Equipo.query.get(equipo_id) if equipo_id else None
        tipo_str = form.tipo_error.data.strip() if form.tipo_error.data else None
        tipo = None
        if tipo_str:
            tipo = TipoError.query.filter_by(codigo=tipo_str).first()
            if not tipo:
                tipo = TipoError(codigo=tipo_str, descripcion=tipo_str)
                db.session.add(tipo)
                db.session.flush()
        s = Solicitud(
            usuario_id=current_user.id,
            equipo_id=equipo.id if equipo else None,
            tipo_error_id=tipo.id if tipo else None,
            descripcion=form.descripcion.data.strip(),
            estado="pendiente"
        )
        db.session.add(s)
        db.session.commit()
        flash("Solicitud registrada.", "success")
        return redirect(url_for("soporte.list"))
    return render_template("soporte_form.html", form=form)