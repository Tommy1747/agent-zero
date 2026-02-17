# Agent Zero + OpenClaw Integration

This integration allows OpenClaw to use Agent Zero as its "secure executor". While OpenClaw handles the user interaction and high-level planning, Agent Zero performs the heavy lifting: code execution, file operations, and complex technical tasks.

## Setup Instructions

### 1. Install and Start Agent Zero
Ensure Agent Zero is running on your VPS or local machine.
```bash
python3 run_ui.py
```

### 2. Configure OpenClaw Skill
Copy the `integrations/openclaw/agent-zero` folder to your OpenClaw skills directory:
```bash
cp -r integrations/openclaw/agent-zero ~/.openclaw/workspace/skills/
```

### 3. Usage
OpenClaw will now have access to the Agent Zero skill. You can tell OpenClaw:
> "Use Agent Zero to analyze my local logs and find any security errors."

OpenClaw will delegate this task to Agent Zero using the specialized `executor` profile.

## Communication Options

### CLI Bridge (Recommended)
The skill uses the `run_executor.py` script to talk to Agent Zero's API. This is the simplest way to get started.

### A2A Protocol
If your OpenClaw instance supports the FastA2A protocol, you can also connect it directly to Agent Zero's A2A endpoint.
1. Enable the A2A server in Agent Zero: **Settings > External Services > Enable A2A Server**.
2. Note your connection URL: `http://localhost:5000/a2a/t-YOUR_TOKEN`.
3. Configure OpenClaw to talk to this URL.

## Benefits
- **Separation of Concerns**: OpenClaw stays focused on communication; Agent Zero stays focused on execution.
- **Security**: Sensitive tasks are executed in Agent Zero's controlled environment.
- **Power**: Leverage Agent Zero's advanced code execution and tool-use capabilities from any OpenClaw channel.
