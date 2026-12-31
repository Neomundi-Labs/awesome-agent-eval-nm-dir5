# Awesome Agent Eval

[![Check Links](https://github.com/summersalt827/awesome-agent-eval/actions/workflows/check-links.yml/badge.svg)](https://github.com/summersalt827/awesome-agent-eval/actions/workflows/check-links.yml)

> A curated, CI-checked list of **agent evaluation tools, benchmarks and methods** — everything you need to answer one question: *how do you know an AI agent is trustworthy?*

AI agents are moving from demos to production. But how to evaluate AI agents is still an open problem: benchmarks are young, safety checks are scattered, and most teams ship agents with no measurable trust layer. This list curates agent evaluation tools, agent benchmarks, evaluation methodologies, and audit practices in one place.

All links are periodically checked by CI — dead links get removed or fixed.

## Contents

- [Benchmarks](#benchmarks)
- [Evaluation Tools & Frameworks](#evaluation-tools--frameworks)
- [Security & Prompt Injection](#security--prompt-injection)
- [Observability & Tracing](#observability--tracing)
- [Trust & Audit](#trust--audit)
- [Methodologies](#methodologies)
- [Claude Code Skills Ecosystem](#claude-code-skills-ecosystem)
- [Contributing](#contributing)

## Benchmarks

Benchmarks and evaluation suites for measuring agent capability.

- [GAIA](https://huggingface.co/datasets/gaia-benchmark/GAIA) — General AI Assistants benchmark: real-world assistant tasks requiring multi-step reasoning.
- [SWE-bench](https://www.swebench.com/) — Real GitHub issues for evaluating software-engineering agents. See also [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/).
- [AgentBench](https://github.com/THUDM/AgentBench) — Evaluating LLMs as agents across 8 environments.
- [τ-bench](https://github.com/sierra-research/tau-bench) — Agent–user interaction benchmark over tool-use and policy compliance.
- [WebArena](https://webarena.dev/) — Realistic web environment for autonomous agent benchmarking.
- [OSWorld](https://github.com/xlang-ai/OSWorld) — Real computer environments (Ubuntu, Windows, macOS) for multimodal agents.
- [MLE-bench](https://github.com/openai/mle-bench) — Machine-learning engineering benchmark from Kaggle competitions.
- [Terminal-Bench](https://www.tbench.ai/) — Terminal command-line agent benchmark.
- [BrowseComp](https://openai.com/index/browsecomp/) — Browser-agent benchmark for locating hard-to-find information.
- [TheAgentCompany](https://the-agent-company.com/) — Office-work agent benchmark in a simulated software company.
- [SWE-Lancer](https://www.openai.com/index/swe-lancer/) — Real freelance software-engineering tasks with market pay rates.

## Evaluation Tools & Frameworks

Tools and frameworks for building your own agent evaluation.

- [promptfoo](https://www.promptfoo.dev/) — CLI and library for LLM/agent eval: red-teaming, regression tests, custom metrics.
- [DeepEval](https://github.com/confident-ai/deepeval) — Pytest-like framework for LLM evaluation with 14+ metrics.
- [OpenAI Evals](https://github.com/openai/evals) — Framework for writing and running eval suites.
- [LangSmith](https://www.langchain.com/langsmith) — Tracing, datasets, and evals for LLM apps and agents.
- [Braintrust](https://www.braintrust.dev/) — Evals, logging, and prompt playground for production AI.
- [Ragas](https://github.com/explodinggradients/ragas) — RAG pipeline evaluation metrics.
- [Inspect](https://inspect.ai-safety-institute.org.uk/) — UK AISI's open framework for large-scale AI safety evaluations.
- [garak](https://github.com/NVIDIA/garak) — LLM vulnerability scanner: probes for jailbreaks, hallucinations, and data leaks.
- [OpenHands](https://github.com/All-Hands-AI/OpenHands) — Agent platform with an evaluation harness for SWE-style tasks.

## Security & Prompt Injection

Detecting and defending against adversarial inputs.

- [Lakera Guard](https://www.lakera.ai/) — Prompt-injection and content-safety detection API.
- [Prompt Guard](https://huggingface.co/meta-llama/Prompt-Guard-86M) — Meta's model for detecting prompt injection and jailbreaks.
- [Rebuff](https://github.com/protectai/rebuff) — Self-hardening prompt-injection detector.
- [mcp-security-scan](https://github.com/NHTanvir/mcp-security-scan) — CLI for finding prompt injection and broad permissions in MCP servers.
- [OWASP LLM Top 10](https://genai.owasp.org/) — Threat taxonomy for LLM applications.

## Observability & Tracing

See what your agent actually does in production.

- [Langfuse](https://langfuse.com/) — Open-source LLM observability: traces, evals, and prompt management.
- [Phoenix](https://phoenix.arize.com/) — Arize's open-source AI observability and evaluation.
- [Helicone](https://www.helicone.ai/) — LLM gateway with logging, caching, and analytics.
- [AgentOps](https://www.agentops.ai/) — Agent monitoring, replay, and compliance tooling.

## Trust & Audit

Projects focused on verifiable trust for agent systems.

- [sprite-trust-inspector](https://github.com/summersalt827/sprite-trust-inspector) — Personal agent on Fly.io Sprites that inspects other agents for leaks, broken connectors, and unsafe patterns.
- [meridian-pay-kb](https://github.com/summersalt827/meridian-pay-kb) — Enterprise knowledge brain with sub-question RBAC and zero-leak retrieval.
- [codegeist-audit-qa](https://github.com/summersalt827/codegeist-audit-qa) — Audit-grade knowledge Q&A for Confluence with teamwork-graph context.

## Methodologies

Practices and disciplines for agent evaluation — the "how", not just the "what".

- [337-assertion eval discipline](https://github.com/summersalt827/multi-agent-workflow) — Tamper-evident assertion suites as the backbone of agent verification ("WorkBuddy builds, Claude Code verifies, the human decides").
- **Three-role corpus tuning matrix** — Calibrate evaluation thresholds with a three-role scoring matrix; keep safety margin below the block threshold.
- **Buried-constraint experiments** — Deliberately planted constraints to test whether an agent notices what it should.
- **Forgetting-detection eval** — Test whether an agent remembers what it must remember across sessions (negative triggers: things that *should* happen but didn't).
- **Agent autonomy prerequisites** — Durable principles, measurable goals, and empirical checking (`/design-principles`, `/project-goals`, `/empirical-research`) as the three dimensions of evaluating whether an agent can be trusted to act autonomously.

## Claude Code Skills Ecosystem

Skills and plugins for agent evaluation workflows.

- [awesome-claude-skills](https://github.com/NHTanvir/awesome-claude-skills) — Curated list of Claude Agent Skills.
- [awesome-claude-plugins](https://github.com/NHTanvir/awesome-claude-plugins) — Curated list of Claude Code plugins.
- [multi-agent-workflow](https://github.com/summersalt827/multi-agent-workflow) — Build/verify/decide pipeline: WorkBuddy writes, Claude Code verifies, the human decides.

## Contributing

PRs welcome. Guidelines:

1. One item per line, linked with a one-line description.
2. The tool must be usable today (no vaporware, no "coming soon").
3. Prefer open-source; paid tools are fine if they are a de-facto standard.
4. Keep descriptions factual — this is an evaluation list, evaluate honestly.

CI checks all links periodically. If you see a dead link, open an issue or PR.

## License

[CC0-1.0](LICENSE)
