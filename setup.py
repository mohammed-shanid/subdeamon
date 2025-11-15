#!/usr/bin/env python3
"""
SubDaemon - Professional Subdomain Enumeration CLI Tool
Setup configuration for pip installation
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    with open(requirements_file) as f:
        requirements = [
            line.strip() 
            for line in f 
            if line.strip() and not line.startswith("#")
        ]

setup(
    name="subdaemon",
    version="1.0.0",
    author="mohammed-shanid",
    author_email="notavailable5488@gmail.com",
    description="🔍 Professional subdomain enumeration CLI tool for security assessments",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mohammed-shanid/subdaemon",
    
    packages=find_packages(exclude=["tests", "docs", "wordlists", ".github"]),
    include_package_data=True,
    
    python_requires=">=3.8",
    install_requires=requirements,
    
    entry_points={
        "console_scripts": [
            "subdaemon=subdaemon.cli.main:main",
        ],
    },
    
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    
    keywords=["subdomain", "enumeration", "security", "cli", "penetration-testing"],
    zip_safe=False,
)
