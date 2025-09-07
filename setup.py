from setuptools import setup

setup(
    name="auto-commit-daemon",
    version="0.1.0",
    py_modules=["auto_commit_daemon"],
    install_requires=[
        "openai",
        "anyio==4.9.0"
    ],
    entry_points={
        "console_scripts": [
            "auto-commit-daemon=auto_commit_daemon:main"
        ]
    },
)