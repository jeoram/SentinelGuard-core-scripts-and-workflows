# SentinelGuard - Malicious Commit Analyzer

SentinelGuard is an automated tool designed to detect suspicious commit messages and malicious code patterns in Pull Requests. It uses a combination of **NLP (CodeBERT)** and **Security Heuristics** to identify potential threats like backdoors, obfuscated code, or deceptive commit descriptions.

## Features
- **Heuristic Analysis**: Detects common malicious patterns (sockets, base64 obfuscation, etc.).
- **NLP Analysis**: Uses CodeBERT to understand the intent behind commit messages and code changes.
- **GitHub Actions Integration**: Automatically runs on every Pull Request to block suspicious changes.
- **Fine-tuning Script**: Includes a training script to adapt the model to specific datasets.

## Structure
- `analyze.py`: Main analysis engine with NLP and heuristic fallback.
- `run_audit.py`: Orchestrator for GitHub Actions.
- `github_utils.py`: Utilities for interacting with the GitHub API.
- `train_sentinel.py`: Training/Fine-tuning script for the model.
- `test_flow.py`: Local test suite.

## Installation
```bash
pip install -r requirements.txt
```

## Local Usage
```bash
python test_flow.py
```

## GitHub Actions
The workflow is located in `.github/workflows/security-audit.yml`. It requires no additional configuration to perform basic audits on Pull Requests.
