from setuptools import setup

setup(
    name="synapse_http_auth",
    version="1.0.0",
    author="Zimbelstern",
    url="https://github.com/Zimbelstern/synapse-http-auth",
    py_modules=['synapse_http_auth'],
    description="Http auth provider module for Matrix Synapse",
    install_requires=['matrix-synapse', 'httpx', 'typing']
)