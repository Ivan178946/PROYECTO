from models.entities import Equipo, Laboratorio, Solicitud, Reserva
from sqlalchemy import func

def get_stats():
    # Conteos básicos
    total_equipos = Equipo.query.count()
    total_labs = Laboratorio.query.count()
    equipos_ok = Equipo.query.filter_by(estado="OK").count()
    equipos_falla = Equipo.query.filter_by(estado="falla").count()
    equipos_mant = Equipo.query.filter_by(estado="mantenimiento").count()
    solicitudes_pend = Solicitud.query.filter_by(estado="pendiente").count()
    reservas_activas = Reserva.query.count()  # simplificado

    return {
        "total_equipos": total_equipos,
        "total_labs": total_labs,
        "equipos_ok": equipos_ok,
        "equipos_falla": equipos_falla,
        "equipos_mant": equipos_mant,
        "solicitudes_pend": solicitudes_pend,
        "reservas_activas": reservas_activas
    }