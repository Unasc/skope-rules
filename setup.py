from setuptools import find_packages, setup

setup(
    name="skope-rules",
    version="1.0.1",
    description="Machine Learning with Interpretable Rules",
    url="https://github.com/scikit-learn-contrib/skope-rules",
    author="see AUTHORS.rst",
    license="BSD 3 clause",
    packages=find_packages(),
    keywords=["learning with rules", "interpretable machine learning"],
    python_requires=">=3.9",
    install_requires=["numpy>=1.23.0", "scikit-learn>=1.2.0", "scipy>=1.10.0", "pandas>=1.5.0", "six"],
)
