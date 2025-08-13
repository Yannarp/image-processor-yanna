from setuptools import setup, find_packages

setup(
    name="image-processor-yanna",
    version="0.1.0",
    author="Yanna R. Peçanha",
    author_email="seu_email@example.com",
    description="Pacote simples para processamento de imagens com Pillow",
    packages=find_packages(),
    install_requires=["Pillow>=10.0.0"],
    python_requires=">=3.7",
)
