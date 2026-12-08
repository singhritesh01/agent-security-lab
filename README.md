# agent-security-lab

[![CI](https://github.com/singhritesh01/agent-security-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/singhritesh01/agent-security-lab/actions/workflows/ci.yml)

Ten hands-on projects that attack and defend **AI agents**: LLM-powered programs that read
untrusted content and take actions with tools. Each project ships as a real tool with a design
doc, threat model, tests, an evaluation with numbers, and a write-up.

| # | Project | What it does | Status |
|---|---------|--------------|--------|
| 01 | [injection-scanner](01-injection-scanner/) | Finds hidden prompt-injection payloads in text, files and web pages before an agent reads them | Design |
| 02 | MCP server security auditor | Audits MCP servers for dangerous tools, poisoned descriptions and over-broad permissions | Planned |
| 03 | Agent firewall proxy | Sits between an agent and its tools and blocks unsafe calls in real time | Planned |
| 04 | RAG poisoning benchmark | Attacks and defends retrieval-augmented agents with poisoned documents | Planned |
| 05 | Autonomous red-team agent | An agent that attacks other agents and reports what broke | Planned |
| 06 | Tool-call anomaly detector | First ML model: flags unusual sequences of agent tool calls | Planned |
| 07 | Fine-tuned injection classifier | A small transformer fine-tuned to detect injections, published on Hugging Face | Planned |
| 08 | Sandboxed code-exec runtime | Lets agents run code without being able to escape | Planned |
| 09 | Agent security eval harness | Benchmarks agents and defenses, with a public leaderboard | Planned |
| 10 | SOC investigation agent (capstone) | A security-operations agent hardened with everything above | Planned |

## Repository layout
```
common/                 shared code (e.g. the Finding model every tool reports with)
01-injection-scanner/   project 1: src/, tests/, docs/design.md
.github/workflows/      CI: lint, type-check, tests, Bandit, Gitleaks
```

## Quick start
```bash
uv sync
uv run pytest
uv run injection-scan --version
```

## How every project is built
Design doc (problem, threat model, architecture) → MVP → tests → evaluation → README with demo → blog post.
See [CONTRIBUTING.md](CONTRIBUTING.md) for branch, commit and PR conventions.

## License
MIT
