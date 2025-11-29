from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SelectField, TextAreaField, DateTimeLocalField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Contraseña", validators=[DataRequired(), Length(min=6)])

class RegisterForm(FlaskForm):
    nombre = StringField("Nombre", validators=[DataRequired(), Length(min=3, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Contraseña", validators=[DataRequired(), Length(min=6)])
    role = SelectField("Rol", choices=[("usuario","Usuario"), ("tecnico","Técnico"), ("admin","Admin")], validators=[DataRequired()])

class LaboratorioForm(FlaskForm):
    nombre = StringField("Nombre", validators=[DataRequired(), Length(max=120)])
    ubicacion = StringField("Ubicación", validators=[DataRequired(), Length(max=200)])
    capacidad = IntegerField("Capacidad", validators=[NumberRange(min=0)])

class EquipoForm(FlaskForm):
    codigo = StringField("Código", validators=[DataRequired(), Length(max=50)])
    estado = SelectField("Estado", choices=[("OK","OK"), ("falla","Falla"), ("mantenimiento","Mantenimiento")], validators=[DataRequired()])
    laboratorio_id = IntegerField("Laboratorio ID", validators=[DataRequired()])

class ReservaForm(FlaskForm):
    laboratorio_id = IntegerField("Laboratorio ID", validators=[DataRequired()])
    fecha_inicio = DateTimeLocalField("Inicio", format="%Y-%m-%dT%H:%M", validators=[DataRequired()])
    fecha_fin = DateTimeLocalField("Fin", format="%Y-%m-%dT%H:%M", validators=[DataRequired()])
    motivo = StringField("Motivo", validators=[Length(max=200)])

class SolicitudForm(FlaskForm):
    equipo_id = IntegerField("Equipo ID")
    tipo_error = StringField("Tipo de error", validators=[Length(max=50)])
    descripcion = TextAreaField("Descripción", validators=[DataRequired(), Length(max=300)])