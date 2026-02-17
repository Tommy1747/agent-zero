---
name: agent-zero
description: "High-performance secure execution engine for code, file operations, and data analysis."
metadata:
  {
    "openclaw":
      {
        "emoji": "🤖",
        "requires": { "bins": ["python3", "curl"] },
      },
  }
---

# Agent Zero Skill

Agent Zero acts as a secure executor for OpenClaw. Use this skill when you need to perform complex technical tasks that require a full terminal, Python environment, or sensitive file system operations.

## Capabilities
- **Code Execution**: Run Python, Node.js, and Shell scripts.
- **File Management**: Advanced file operations and data processing.
- **System Tasks**: Local configuration and security audits.

## Usage

OpenClaw can delegate tasks to Agent Zero using the `run_executor.py` script.

### Execute a complex task
```bash
python3 run_executor.py "Write a script to analyze all CSV files in the data directory and output a summary report"
```

### Run a specific script
```bash
python3 run_executor.py "Execute the script at /path/to/script.py and return its output"
```

## Integration Details
This skill connects to the Agent Zero instance running on the same machine or local network. It uses the Agent Zero API to perform tasks in a specialized `executor` profile designed for machine-to-machine communication.
