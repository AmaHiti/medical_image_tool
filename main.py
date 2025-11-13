# main.py
from utils.file_utils import load_image
from core.basic_operations import image_info, color_conversions, histogram_analysis, geometric_transformations
from advanced.noise_reduction import apply_filters
from advanced.edge_detection import detect_edges
from advanced.segmentation import segment_image

# Load image
image = load_image("assets/sample_xray.jpg")

# Part A - Basic Operations
print("\n--- BASIC OPERATIONS ---")
image_info(image)
gray, hsv, binary = color_conversions(image)
equalized = histogram_analysis(gray)
geometric_transformations(image)

# Part B - Advanced Operations
print("\n--- ADVANCED OPERATIONS ---")
gaussian, median, average = apply_filters(gray)
sobel, canny, sharpened = detect_edges(gray)
th_global, th_otsu = segment_image(gray)

print("\n✅ All processing complete! Check the 'results' folder for outputs.")
