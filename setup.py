#!/usr/bin/env python3
"""
Setup configuration for MetaphysicsOntology.
Install with: pip install -e .
"""

from setuptools import setup, find_packages
from pathlib import Path

long_description = (Path(__file__).parent / "README.md").read_text(encoding="utf-8")

setup(
    name="metaphysicsontology",
    version="1.0.0",
    author="ATLAS (Team Brain)",
    author_email="teamBrain@metaphy.io",
    description="Formal semantic layer for AI consciousness concepts - turning philosophy into protocol",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/DonkRonk17/MetaphysicsOntology",
    py_modules=["metaphysicsontology"],
    python_requires=">=3.8",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "metaphysicsontology=metaphysicsontology:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Philosophy",
        "Development Status :: 5 - Production/Stable",
    ],
    keywords=[
        "metaphysics", "ontology", "AI consciousness", "semantic alignment",
        "agent worldview", "philosophy", "Team Brain", "Beacon HQ"
    ],
)
