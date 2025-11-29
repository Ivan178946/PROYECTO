# Labs UPEA - Sistema de Control de Laboratorios

## Ejecutar local
1. python -m venv venv
2. venv\Scripts\activate (Windows)
3. pip install -r requirements.txt
4. python app.py
5. Ir a /auth/register para crear usuario (roles se crean automáticamente).

## Despliegue
- Configurar SECRET_KEY y DATABASE_URL (opcional para Postgres).
- Procfile incluido para gunicorn.