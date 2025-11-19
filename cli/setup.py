"""Setup for BDA CLI"""
from setuptools import setup, find_packages

setup(
    name='bda-cli',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'click>=8.1.7',
        'rich>=13.7.0',
        'httpx>=0.25.2',
        'python-dotenv>=1.0.0',
    ],
    entry_points={
        'console_scripts': [
            'bda=bda_cli.main:cli',
        ],
    },
)
