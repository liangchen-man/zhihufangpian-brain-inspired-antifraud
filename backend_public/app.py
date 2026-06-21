"""
Public demo stub application.
Core detection algorithms, API credentials, model weights,
and production rules are withheld.
"""
from flask import Flask
from routes.detection_api_stub import detection_bp

app = Flask(__name__)
app.register_blueprint(detection_bp, url_prefix='/api')


@app.route('/api/health')
def health():
    return {"status": "ok", "mode": "stub", "version": "public-companion-1.0.0"}


if __name__ == '__main__':
    print("Starting public stub demo server...")
    print("All endpoints return stub responses. See README.md for details.")
    app.run(host='0.0.0.0', port=5000, debug=True)
