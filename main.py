#!/usr/bin/env python3
"""Leo Tools — A simple CLI for testing the agent swarm."""

import argparse
import sys


def cmd_version():
    """Print version."""
    print("leo-tools v0.1.0")


def cmd_echo(args):
    """Echo a message back."""
    print(args.message)


def cmd_greet(args):
    """Greet a user by name."""
    print(f"Hello, {args.name}!")


def main():
    parser = argparse.ArgumentParser(description="Leo Tools CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # version command
    parser.add_argument("--version", action="store_true", help="Show version")

    # echo command
    echo_parser = subparsers.add_parser("echo", help="Echo a message")
    echo_parser.add_argument("message", help="Message to echo")

    # greet command
    greet_parser = subparsers.add_parser("greet", help="Greet a user by name")
    greet_parser.add_argument("--name", required=True, help="Name to greet")

    args = parser.parse_args()

    if args.version:
        cmd_version()
        return 0

    if args.command == "echo":
        cmd_echo(args)
        return 0

    if args.command == "greet":
        cmd_greet(args)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
