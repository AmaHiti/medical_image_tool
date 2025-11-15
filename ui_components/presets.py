# ui_components/presets.py
from advanced import noise_reduction, edge_detection
from core import histogram_and_transform

def apply_mri_preset(file_handler):
    """Apply a simple MRI preset: denoise + sharpen"""
    if file_handler.processed_img is None:
        return
    noise_reduction.gaussian_blur(file_handler, update_overlay=True)
    edge_detection.sharpen(file_handler, update_overlay=True)
    file_handler.update_status("MRI Preset Applied")

def apply_xray_preset(file_handler):
    """Apply a simple X-ray preset: CLAHE"""
    if file_handler.processed_img is None:
        return
    histogram_and_transform.apply_clahe(file_handler, update_overlay=True)
    file_handler.update_status("X-ray Preset Applied")
