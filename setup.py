from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="smart-document-analyzer",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Smart Document Analyzer - OCR Pipeline with NLP Entity Extraction",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/smart-document-analyzer",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Multimedia :: Graphics :: Viewers",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pytesseract>=0.3.10",
        "opencv-python>=4.8.0",
        "numpy>=1.24.3",
        "Pillow>=10.0.0",
        "spacy>=3.6.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "smart-doc-analyzer=main:main",
        ],
    },
)
