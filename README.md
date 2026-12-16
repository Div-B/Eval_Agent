# Eval_Agent

Eval Agent is an evaluation framework designed to systematically
assess the correctness, reliability, and execution behaviour of
AI agents through repeatable benchmarks.

The project aims to address a key challenge in agentic AI systems:
determining whether an agent completes a task correctly, identifying
why it fails, and measuring its reliability across different
configurations.

The framework currently uses deterministic mock agents to establish
a testable evaluation foundation without requiring external LLM
providers or paid API calls.

## Architecture

### Current Evaluation Flow

```mermaid
flowchart TD
    A[Benchmark Cases] --> B[Evaluation Runner]
    B -->|Task Input| C[Agent]
    C -->|Actual Output| B
    B --> D[Exact-Match Evaluator]
    A -->|Expected Output| D
    D --> E[Case Result]
    C -->|Execution Error| F[Error Result]
```

Agent execution is separated from correctness evaluation.
Agents receive only the task input, while the evaluator
compares the generated response against the expected output.

This separation allows different agent implementations to be
evaluated without modifying the core runner.

### Target Architecture

The following diagram illustrates the planned architecture
of the completed platform.

![Eval Agent Target Architecture](docs/images/Architecture.png)