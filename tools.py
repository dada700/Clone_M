import os
import subprocess

def write_file(filepath: str, content: str) -> str:
    """Creates or overwrites a file with the given content."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) else None
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Success: File '{filepath}' saved."
    except Exception as e:
        return f"Error writing file: {e}"

def read_file(filepath: str) -> str:
    """Reads and returns the content of a file."""
    try:
        if not os.path.exists(filepath):
            return f"Error: File '{filepath}' does not exist."
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def run_command(command: str) -> str:
    """Executes a safe terminal command and returns output."""
    blocked = ["rm -rf", "format", "del /f", "shutdown"]
    if any(b in command.lower() for b in blocked):
        return "Blocked: Potentially destructive command."
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=30
        )
        output = result.stdout.strip() or result.stderr.strip()
        return output if output else "Command executed successfully (no output)."
    except Exception as e:
        return f"Command execution error: {e}"
