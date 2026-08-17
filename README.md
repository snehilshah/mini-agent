# Mini Agent

A minimal, autonomous AI coding agent powered by OpenAI-compatible APIs and function calling.

## Overview

Mini Agent operates as a localized code assistant capable of inspecting, modifying, and executing code in a sandboxed environment through an iterative ReAct feedback loop.

## Key Features

- **Directory Inspection**: Lists file hierarchy, sizes, and directory status.
- **File Reading**: Reads local files with safety boundaries and character truncation limits.
- **File Writing**: Creates or updates files, automatically creating missing parent directories.
- **Python Execution**: Runs Python scripts in an isolated subprocess with timeout and stream capture.
- **Autonomous Feedback Loop**: Chains tool requests and responses until completing complex multi-step tasks.
