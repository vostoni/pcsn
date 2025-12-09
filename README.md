# PCSN: Persistent Cognitive State Network

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A minimal cognitive architecture for **coherent, updatable world models** in language agents.

## 🎯 Problem
LLMs are **stateless**: they cannot track dynamic facts across conversations (e.g., "Mario earns 1500€ → now 2000€").

## 💡 Solution
PCSN separates:
- **Perception**: uses a small LLM (e.g., Llama 3) to extract structured facts from text,
- **State**: maintains a persistent, updatable world model,
- **Query**: answers by reading from state, not generating from context.

## 🚀 Quick Start
```bash
pip install -e .
pip install -r requirements.txt