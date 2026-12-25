Clone_M (Clone Mind) 🧠🇪🇹

Clone Mind is an open-source, local-first autonomous coding and task agent designed to run efficiently on consumer hardware (such as low-VRAM GPUs) while providing native bilingual support for Amharic (in both Ge'ez/Fidel and Latin scripts) and English.

🎯 Mission & Vision

Most modern AI developer tools rely heavily on expensive cloud infrastructure and lack native support for underrepresented languages. Clone Mind bridges this gap by empowering developers, students, and builders in Ethiopia and across the globe to automate workflows, generate code, and manage local tasks offline.

✨ Key Features

• Local-First Execution: Powered by local LLM backends (such as Ollama) to run smoothly on modest laptops without requiring cloud APIs.
• Bilingual Understanding: Built to comprehend and respond naturally in both English and Amharic (አማርኛ / Amharic Latin).
• Autonomous Task & Coding Workflows: Capable of file system operations, terminal execution, and iterative code generation via tools.py.
• Lightweight & Extensible: Clean Python architecture designed for easy customization and low resource overhead.

🛠️ Quick Start


1. Prerequisites

• Python 3.10+
• Ollama installed locally with a coding model (e.g., ollama pull qwen2.5-coder)

2. Installation

bash
git clone https://github.com/dada700/Clone_M.git
cd Clone_M
pip install -r requirements.txt
Use code with caution.

3. Run the Agent

bash
python agent.py
Use code with caution.

🚀 Roadmap

• [x] Core local agent loop & Ollama integration
• [x] Bilingual prompt routing (Amharic Ge'ez, Amharic Latin, and English)
• [x] Offline file & terminal tool-calling sandbox (tools.py)
• [ ] Interactive CLI chat loop with Rich terminal UI
• [ ] Lightweight local GUI package release

🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit pull requests to help expand local-first AI tooling for underrepresented languages.

📄 License

Distributed under the MIT License. See LICENSE for more information.
