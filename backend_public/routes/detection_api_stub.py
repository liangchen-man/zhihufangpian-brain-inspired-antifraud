"""
Public detection API stubs.
Production models, credentials, and decision logic are withheld.
"""
from flask import Blueprint, request, jsonify

detection_bp = Blueprint('detection', __name__)


def _stub_response(modality: str) -> dict:
    return {
        "risk_score": 0.0,
        "confidence": 0.0,
        "confidence_list": [],
        "decision": "stub_only",
        "modality": modality,
        "explanation": (
            "This public repository exposes API shape only. "
            "Production model, decision rules, API credentials, "
            "and preprocessing details are withheld for privacy "
            "and intellectual-property reasons."
        ),
        "explanation_cues": {
            "gradcam_path": None,
            "fft_path": None,
            "rule_matches": [],
            "note": "Visualization examples are provided as report assets only."
        }
    }


@detection_bp.route('/detect/text', methods=['POST'])
def detect_text():
    return jsonify(_stub_response('text'))


@detection_bp.route('/detect/image', methods=['POST'])
def detect_image():
    return jsonify(_stub_response('image'))


@detection_bp.route('/detect/audio', methods=['POST'])
def detect_audio():
    return jsonify(_stub_response('audio'))


@detection_bp.route('/detect/video', methods=['POST'])
def detect_video():
    return jsonify(_stub_response('video'))


@detection_bp.route('/explain', methods=['POST'])
def explain():
    return jsonify({
        "gradcam_path": None,
        "fft_path": None,
        "rule_matches": [],
        "similar_cases": [],
        "note": (
            "The released paper may show Grad-CAM/FFT figures, "
            "but production generation code and model internals "
            "are not included in this public repository."
        )
    })
