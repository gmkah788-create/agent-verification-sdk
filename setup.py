from setuptools import setup, find_packages

setup(
    name="verification-sdk",
    version="1.0.0",
    py_modules=["verification_sdk"],
    install_requires=[
        "requests>=2.25.0",
    ],
    author="Enterprise AI Orchestration Suite",
    description="Autonomous Governance & Verification SDK for AI Agents",
    long_description=open("README.md", encoding="utf-8").read() if open("README.md") else "",
    long_description_content_type="text/markdown",
    python_requires=">=3.8",
)