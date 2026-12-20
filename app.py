import json, logging, time
from flask import Flask, request, jsonify, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

STUDENT_ID = "20222022421"   

app = Flask(__name__)
notes = []


class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "time": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "student_id": STUDENT_ID,
        })

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
log = logging.getLogger("notes")
log.addHandler(handler)
log.setLevel(logging.INFO)


REQUESTS = Counter("http_requests_total", "Toplam istek", ["method", "endpoint", "status"])
LATENCY = Histogram("http_request_duration_seconds", "Yanıt süresi", ["endpoint"])

@app.before_request
def start_timer():
    request._start = time.time()

@app.after_request
def record(resp):
    LATENCY.labels(request.path).observe(time.time() - request._start)
    REQUESTS.labels(request.method, request.path, resp.status_code).inc()
    return resp


@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/notes")
def list_notes():
    log.info("notes listed, count=%d", len(notes))
    return jsonify(notes)

@app.post("/notes")
def add_note():
    data = request.get_json(silent=True) or {}
    if "text" not in data:
        log.warning("note rejected: missing 'text'")
        return jsonify(error="text required"), 400
    notes.append(data["text"])
    log.info("note added")
    return jsonify(ok=True), 201

@app.get("/error")           
def error():
    log.error("simulated failure")
    return jsonify(error="boom"), 500

@app.get("/slow")           
def slow():
    time.sleep(2)
    return jsonify(status="slow done")

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)