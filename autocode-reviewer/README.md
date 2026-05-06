#  AutoCode-Reviewer

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)

AutoCode-Reviewer is an LLM-driven Multi-Agent system designed to automate code reviews, detect potential bugs, and generate comprehensive project documentation dynamically.

##  Features

- **Automated Code Review:** Analyzes Git Diff and identifies potential bugs, security vulnerabilities, and bad code smells.
- **Context-Aware Suggestions:** Uses long-chain reasoning to understand the broader context of your codebase, not just isolated lines.
- **Auto Documentation:** Generates missing docstrings and updates `README.md` based on new commits.
- **Multi-Agent Architecture:** Separates the concerns of code analysis (Reviewer Agent) and technical writing (Doc-Gen Agent) to reduce hallucinations.



1. **Trigger:** A new Commit or Pull Request is pushed.
2. **Context Gathering:** The system fetches the diff and the relevant surrounding code blocks.
3. **Reviewer Agent (Long-chain Reasoning):** 
   - Analyzes logic flow.
   - Cross-checks with best practices.
   - Outputs a detailed review report.
4. **Doc-Gen Agent:** Generates inline comments and technical specs for the approved changes.

##  Tech Stack
- Core Engine: Large Language Models (Heavy reliance on large context windows & high token throughput)
- Framework: Python, LangChain / Native API calls

##  Installation (WIP)
```bash
git clone [https://github.com/yourusername/autocode-reviewer.git](https://github.com/yourusername/autocode-reviewer.git)
cd autocode-reviewer
pip install -r requirements.txt
