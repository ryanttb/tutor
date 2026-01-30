"""
Setup script for robot_fleet package (optional).
"""

from setuptools import setup, find_packages

setup(
    name="robot_fleet",
    version="0.1.0",
    description="A package for managing a fleet of pallet-moving robots",
    packages=find_packages(),
    python_requires=">=3.7",
)
