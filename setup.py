"""Setup configuration for VBench runner."""

from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="vbench-runner",
    version="1.0.0",
    author="VBench Team",
    description="Runner and CLI wrapper for VBench video generation benchmarks",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mma1226/VBench",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "vbench>=0.1.5",
        "vbench2>=0.1.1",
        "torch>=2.0.0",
        "torchvision>=0.15.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    entry_points={
        "console_scripts": [
            "vbench-run=scripts.run_evaluation:main",
        ],
    },
)
