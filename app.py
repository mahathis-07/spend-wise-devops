import importlib
import os

from flask import Flask, jsonify

# One module per team member. A module that doesn't exist yet is skipped,
# so nobody has to edit this file when they add their feature.
FEATURE_MODULES = ["routes_add", "routes_view", "routes_summary", "routes_budget", "routes_ui"]


def create_app():
    app = Flask(__name__)

    @app.route("/health")
    def health():
        return jsonify(status="ok", version=os.getenv("APP_VERSION", "dev"))

    for name in FEATURE_MODULES:
        try:
            module = importlib.import_module(name)
        except ModuleNotFoundError as error:
            if error.name == name:
                continue
            raise
        app.register_blueprint(module.bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)