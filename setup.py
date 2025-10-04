#!/usr/bin/env python3
"""
Setup script for the Perplexity API Client package.
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements from requirements.txt
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="perplexity-api-client",
    version="1.0.0",
    author="Perplexity API Client Contributors",
    author_email="",
    description="A comprehensive Python client for the Perplexity AI API",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/perplexity-api-client",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-asyncio",
            "black",
            "flake8",
            "mypy",
            "twine",
        ],
    },
    entry_points={
        "console_scripts": [
            "perplexity-example=perplexity_api.example:main",
        ],
    },
    keywords="perplexity ai api client chat completion streaming",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/perplexity-api-client/issues",
        "Source": "https://github.com/yourusername/perplexity-api-client",
        "Documentation": "https://github.com/yourusername/perplexity-api-client#readme",
        "Changelog": "https://github.com/yourusername/perplexity-api-client/blob/main/CHANGELOG.md",
    },
    include_package_data=True,
    zip_safe=False,
)
