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


def main():
    parser = argparse.ArgumentParser(description="Leo Tools CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # version command
    parser.add_argument("--version", action="store_true", help="Show version")

    # echo command
    echo_parser = subparsers.add_parser("echo", help="Echo a message")
    echo_parser.add_argument("message", help="Message to echo")

    args = parser.parse_args()

    if args.version:
        cmd_version()
        return 0

    if args.command == "echo":
        cmd_echo(args)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
