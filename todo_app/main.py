#!/usr/bin/env python3
"""
Todo Application - In-Memory Console App

A simple command-line todo application that runs fully in memory.
"""

import sys
import os
# Add the current directory to the path so imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cli.cli_interface import CLIInterface

def main():
    """Main entry point for the todo application."""
    cli = CLIInterface()
    cli.run()

if __name__ == "__main__":
    main()