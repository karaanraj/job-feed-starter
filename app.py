"""HTTP API for the fresher job feed."""
import os
from pathlib import Path
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

_CANDIDATES = [
    Path(__file__).resolve().parent / "data" / "jobs.json",
    Path.cwd() / "data" / "jobs.json",
]
DATA_PATH = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])
JOBS = load(DATA_PATH)

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


@app.get("/")
def index():
    return jsonify(
        {
            "service": "job-feed-api",
            "endpoints": {
                "jobs": "/jobs?city=Pune&q=analyst",
                "health": "/health",
            },
        }
    )


@app.get("/health")
def health():
    return jsonify({"ok": True, "total_jobs": len(JOBS)})


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_raw = request.args.get("fresher_only", "true").strip().lower()
    fresher_only = fresher_raw not in {"false", "0", "no"}
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
