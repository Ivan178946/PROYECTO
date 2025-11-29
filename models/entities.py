from datetime import datetime
from flask_login import UserMixin
from models import db

# Roles: admin, tecnico, usuario
class Role(db.Model):
    __tablename__ = "roles"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.String(150))

class User(UserMixin, db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=True)
    role = db.relationship("Role", backref="usuarios")

class Laboratorio(db.Model):
    __tablename__ = "laboratorios"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    ubicacion = db.Column(db.String(200), nullable=False)
    capacidad = db.Column(db.Integer, default=0)
    equipos = db.relationship("Equipo", backref="laboratorio", cascade="all, delete-orphan")
    reservas = db.relationship("Reserva", backref="laboratorio", cascade="all, delete-orphan")

class Equipo(db.Model):
    __tablename__ = "equipos"
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False)
    estado = db.Column(db.String(20), nullable=False, default="OK")  # OK, falla, mantenimiento
    laboratorio_id = db.Column(db.Integer, db.ForeignKey("laboratorios.id"), nullable=False)
    inventarios = db.relationship("Inventario", backref="equipo", cascade="all, delete-orphan")
    softwares = db.relationship("SoftwareInstalado", backref="equipo", cascade="all, delete-orphan")
    mantenimientos = db.relationship("Mantenimiento", backref="equipo", cascade="all, delete-orphan")

class Inventario(db.Model):
    __tablename__ = "inventario"
    id = db.Column(db.Integer, primary_key=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey("equipos.id"), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # hardware|software
    descripcion = db.Column(db.String(200), nullable=False)
    cantidad = db.Column(db.Integer, default=1)

class SoftwareInstalado(db.Model):
    __tablename__ = "software_instalado"
    id = db.Column(db.Integer, primary_key=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey("equipos.id"), nullable=False)
    nombre = db.Column(db.String(120), nullable=False)
    version = db.Column(db.String(50))

class TipoError(db.Model):
    __tablename__ = "tipos_error"
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.String(200), nullable=False)

class Mantenimiento(db.Model):
    __tablename__ = "mantenimientos"
    id = db.Column(db.Integer, primary_key=True)
    equipo_id = db.Column(db.Integer, db.ForeignKey("equipos.id"), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # preventivo|correctivo
    detalle = db.Column(db.String(200))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    tecnico_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=True)

class Solicitud(db.Model):
    __tablename__ = "solicitudes"
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    equipo_id = db.Column(db.Integer, db.ForeignKey("equipos.id"), nullable=True)
    tipo_error_id = db.Column(db.Integer, db.ForeignKey("tipos_error.id"), nullable=True)
    descripcion = db.Column(db.String(300), nullable=False)
    estado = db.Column(db.String(20), default="pendiente")  # pendiente|en_proceso|resuelto
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

class Reserva(db.Model):
    __tablename__ = "reservas"
    id = db.Column(db.Integer, primary_key=True)
    laboratorio_id = db.Column(db.Integer, db.ForeignKey("laboratorios.id"), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    fecha_inicio = db.Column(db.DateTime, nullable=False)
    fecha_fin = db.Column(db.DateTime, nullable=False)
    motivo = db.Column(db.String(200))