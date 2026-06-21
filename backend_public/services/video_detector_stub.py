"""
Public video detection stub.
Production model (Aliyun FaceBody API), per-frame inference loop,
and preprocessing pipeline are withheld.
"""


def detect_video_forgery(video_path: str) -> dict:
    """
    Public demo stub.

    The production implementation uses:
    - Aliyun FaceBody API for per-frame face detection
    - Frame sampling with batch processing
    - Confidence accumulation across frames
    - Grad-CAM generation via EfficientNet-B4

    Production model, decision rules, API credentials, and
    preprocessing details are withheld for privacy and IP reasons.
    """
    return {
        "risk_score": 0.0,
        "average_confidence": 0.0,
        "confidence_list": [],
        "max_confidence_frame_index": -1,
        "decision": "stub_only",
        "explanation": (
            "This public repository exposes API shape only. "
            "See report figures for Grad-CAM/FFT visual examples."
        )
    }
