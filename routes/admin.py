from flask import Blueprint, render_template
from flask_login import login_required, current_user
from services.stats import get_stats

admin_bp = Blueprint("admin", __name__, template_folder="../templates")

def is_admin():
    return hasattr(current_user, "role") and current_user.role and current_user.role.nombre == "admin"

@admin_bp.route("/stats")
@login_required
def stats():
    if not is_admin():
        return render_template("admin_stats.html", error="Acceso restringido solo a administradores.")
    data = get_stats()
    return render_template("admin_stats.html", data=data)