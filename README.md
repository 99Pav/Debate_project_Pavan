# Advanced Multi-Agent Debate System (v2)

This upgraded project implements an intelligent debate DAG with the following features:
- Topic classification and knowledge extraction (KnowledgeNode).
- Adaptive agents (Scientist & Philosopher) that rebut and reference opponent arguments.
- Hybrid online/offline behavior: uses OpenAI if `OPENAI_API_KEY` is set; otherwise uses deterministic offline generators.
- Improved Judge with optional GPT evaluation and heuristic fallback.
- Strict turn validation, repetition prevention, and memory management.
- CLI interface and full logging (`debate_log.txt`).
- DAG diagram (`dag.dot` and `dag_diagram.png`).

## How to run

Double-click `run.bat` on Windows (creates venv, installs deps, runs `main.py`), or from terminal:
```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

To enable better (AI) responses, set `OPENAI_API_KEY` in your environment before running:
- Windows (PowerShell): `$env:OPENAI_API_KEY = 'sk-...'`
- Windows (cmd): `set OPENAI_API_KEY=sk-...`

If the key is not present, the program will use offline logic but still produce coherent debates.