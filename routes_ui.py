from flask import Blueprint, render_template

bp = Blueprint("ui", __name__)


@bp.route("/", methods=["GET"])
def dashboard():
    return render_template("index.html")
