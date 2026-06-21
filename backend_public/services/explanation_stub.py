"""
Public explanation stub.
The production implementation generates Grad-CAM++ heatmaps
and FFT spectra from model internals; only API shape is exposed here.
"""


def generate_explanation(image_path: str) -> dict:
    """
    Public explanation stub.

    The released paper may show Grad-CAM/FFT figures, but production
    generation code and model internals are not included in this
    public repository.
    """
    return {
        "gradcam_path": None,
        "fft_path": None,
        "rule_matches": [],
        "note": (
            "Visualization examples are provided as report assets only. "
            "Production explanation pipeline (Grad-CAM++ via EfficientNet-B4 "
            "gradients, FFT magnitude spectrum) is withheld."
        )
    }
