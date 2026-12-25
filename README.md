Clone_M (Clone Mind)

Local-First Autonomous Coding & Task Agent for Consumer Hardware
Clone Mind is an open-source, cross-platform AI agent engineered to run efficiently on standard laptops and low-VRAM GPUs. It provides native bilingual comprehension and execution in Amharic (both Ge'ez and Latin scripts) and English without relying on external cloud APIs.

Architectural Overview

• Local-First Execution: Connects directly to local inference backends (such as Ollama) for private, offline operation.
• Bilingual Intelligence: Built from the ground up to process and respond naturally in English and Amharic.
• Autonomous Tooling: Equipped with safe file system read/write capabilities and terminal command execution (tools.py).
• Universal Cross-Platform Access: Includes a zero-setup browser interface (index.html) alongside one-click launchers for Windows (start.bat), macOS, and Linux (start.sh).

Quick Start


1. Browser Interface (Zero Setup)

Open index.html directly in any modern web browser (Chrome, Edge, Firefox) with Ollama running locally.

2. One-Click Launchers

• Windows: Double-click start.bat
• macOS / Linux: Run bash start.sh

3. Python CLI Environment

bash
git clone https://github.com/dada700/Clone_M.git
cd Clone_M
pip install -r requirements.txt
python agent.py
Use code with caution.

Roadmap

• [x] Core local agent loop and Ollama API integration
• [x] Bilingual prompt routing (Amharic Ge'ez, Amharic Latin, and English)
• [x] File system and terminal tool-calling module (tools.py)
• [x] Universal zero-dependency Web UI (index.html)
• [ ] Interactive multi-step planning and memory persistence

License

Distributed under the MIT License. See LICENSE for full terms.
