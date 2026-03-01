"""Tests for leo-tools."""

import subprocess
import sys


def test_version():
    """Test --version flag."""
    result = subprocess.run(
        [sys.executable, "main.py", "--version"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0
    assert "leo-tools v0.1.0" in result.stdout


def test_echo():
    """Test echo command."""
    result = subprocess.run(
        [sys.executable, "main.py", "echo", "hello world"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0
    assert "hello world" in result.stdout


def test_greet():
    """Test greet command."""
    result = subprocess.run(
        [sys.executable, "main.py", "greet", "--name", "Alice"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0
    assert "Hello, Alice!" in result.stdout


def test_no_command():
    """Test running without command shows help."""
    result = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert "usage:" in result.stdout.lower() or "usage:" in result.stderr.lower()
