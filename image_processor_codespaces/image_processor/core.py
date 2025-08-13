from PIL import Image, ImageFilter

def open_image(path: str) -> Image.Image:
    """Abre uma imagem e retorna um objeto PIL.Image."""
    return Image.open(path)

def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    """Redimensiona a imagem para as dimensões especificadas."""
    return image.resize((width, height))

def convert_grayscale(image: Image.Image) -> Image.Image:
    """Converte a imagem para escala de cinza."""
    return image.convert("L")

def apply_blur(image: Image.Image, radius: int = 2) -> Image.Image:
    """Aplica um efeito de desfoque (blur) à imagem."""
    return image.filter(ImageFilter.GaussianBlur(radius))

def save_image(image: Image.Image, path: str) -> None:
    """Salva a imagem no caminho especificado."""
    image.save(path)
