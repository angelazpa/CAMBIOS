#!/usr/bin/env python3

from flask import Flask, jsonify
from flask_cors import CORS
import subprocess
import json
import datetime

app = Flask(__name__)
CORS(app)


@app.route('/api/test', methods=['GET'])
def speed_test():
    try:
        # speedtest-cli produce json con --json
        raw = subprocess.check_output(
            ["/var/www/tlaxicom/venv/bin/speedtest-cli", "--json"],
            stderr=subprocess.STDOUT,
            timeout=90
        ).decode('utf-8')
        
        result = json.loads(raw)
        timestamp = datetime.datetime.utcnow().isoformat() + 'Z'
        
        # construir respuesta limpia
        return jsonify({
            "timestamp": timestamp,
            "ping": result.get("ping"),
            "download": result.get("download"),
            "upload": result.get("upload"),
            "server": result.get("server", {}),
            "raw": result
        })
        
    except subprocess.CalledProcessError as e:
        return jsonify({
            "error": "speedtest-cli failed",
            "detail": e.output.decode('utf-8', errors='ignore')
        }), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/')
def index():
    return "TLAXICOM Speedtest API OK"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)