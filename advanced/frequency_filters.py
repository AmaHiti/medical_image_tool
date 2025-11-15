# advanced/frequency_filters.py
import cv2
import numpy as np
from utils.file_handler import FileHandler

def ideal_low_pass(file_handler: FileHandler, D0=30):
    _frequency_filter(file_handler, D0, kind='ideal', pass_type='low')

def ideal_high_pass(file_handler: FileHandler, D0=30):
    _frequency_filter(file_handler, D0, kind='ideal', pass_type='high')

def gaussian_low_pass(file_handler: FileHandler, D0=30):
    _frequency_filter(file_handler, D0, kind='gaussian', pass_type='low')

def gaussian_high_pass(file_handler: FileHandler, D0=30):
    _frequency_filter(file_handler, D0, kind='gaussian', pass_type='high')


def _frequency_filter(file_handler: FileHandler, D0, kind='ideal', pass_type='low'):
    if file_handler.processed_img is None:
        print("No image loaded for FFT filter")
        return

    file_handler.save_undo_state()
    img = file_handler.processed_img

    # Convert to grayscale if necessary
    if len(img.shape) != 2:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # FFT
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)

    rows, cols = img.shape
    crow, ccol = rows // 2, cols // 2

    # Create filter mask
    mask = np.zeros((rows, cols), np.float32)
    for u in range(rows):
        for v in range(cols):
            D = np.sqrt((u - crow)**2 + (v - ccol)**2)
            if kind == 'ideal':
                mask[u, v] = 1 if (D <= D0 and pass_type=='low') or (D > D0 and pass_type=='high') else 0
            elif kind == 'gaussian':
                mask[u, v] = np.exp(-(D**2)/(2*(D0**2))) if pass_type=='low' else 1 - np.exp(-(D**2)/(2*(D0**2)))

    # Apply mask and inverse FFT
    fshift = dft_shift * mask
    f_ishift = np.fft.ifftshift(fshift)
    img_back = np.fft.ifft2(f_ishift)
    img_back = np.abs(img_back)
    img_back = np.uint8(np.clip(img_back, 0, 255))

    file_handler.processed_img = img_back
    file_handler.display_image(img_back, file_handler.img_canvas2)
    print(f"{kind.capitalize()} {pass_type.capitalize()} Pass applied (D0={D0})")
