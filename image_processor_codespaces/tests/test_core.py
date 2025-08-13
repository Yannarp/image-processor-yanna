import os
from image_processor import open_image, resize_image, convert_grayscale, apply_blur, save_image

def test_image_processing():
    img = open_image("tests/img1.jpg")
    img_resized = resize_image(img, 100, 100)
    img_gray = convert_grayscale(img_resized)
    img_blur = apply_blur(img_gray, radius=1)

    save_image(img_blur, "tests/output.jpg")
    assert os.path.exists("tests/output.jpg")
