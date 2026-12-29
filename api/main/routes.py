from . import auth_bp

@auth_bp.route("/ping")
def ping():
    return "pong"