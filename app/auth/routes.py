from flask import render_template
from app.auth import bp


@bp.get("/login")
def login():
    return render_template("auth/login.html")