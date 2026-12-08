from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify, render_template, send_from_directory

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "assets"),
    static_url_path="/assets",
)


@app.route("/")
def index():
    """Render the Echolens landing page."""
    return render_template("index.html")


@app.route("/privacy.html")
@app.route("/privacy")
def privacy():
    """Render the privacy notice page."""
    return render_template("privacy.html")


@app.route("/terms.html")
@app.route("/terms")
def terms():
    """Render the terms of service page."""
    return render_template("terms.html")


@app.route("/static/<path:filename>")
def landing_static(filename: str):
    """Serve landing-specific CSS and JS files from the static directory."""
    return send_from_directory(BASE_DIR / "static", filename)


@app.route("/api/health")
def health():
    """Return service health status."""
    return jsonify({"status": "ok", "app": "echolens-landing"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
