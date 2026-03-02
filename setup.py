# ABOUTME: Package configuration for Demo 020-100 sample application.
# ABOUTME: Enables python setup.py sdist bdist_wheel for artifact generation.
from setuptools import find_packages, setup

setup(
    name="demo-020-100",
    version="1.0.0",
    description="Sample application for Advanced Buildspec Usage demo",
    packages=find_packages(),
    install_requires=[
        "flask>=3.0,<4.0",
    ],
    python_requires=">=3.11",
)
