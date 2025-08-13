# Image Processor Yanna

Pacote simples para processamento de imagens usando Python e Pillow.

## Instalação
```bash
pip install image-processor-yanna
```

## Uso
```python
from image_processor import open_image, resize_image, convert_grayscale, apply_blur, save_image

img = open_image("minha_foto.jpg")
img = resize_image(img, 200, 200)
img = convert_grayscale(img)
img = apply_blur(img, radius=3)
save_image(img, "saida.jpg")
```
