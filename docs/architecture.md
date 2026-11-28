Planned components:
Benchmark case: Holds an input and expected output.
Agent: Receives the input and produces an output.
Evaluator: Compares actual output with the expected answer.
Runner: Coordinates execution and records results and errors.

Benchmark case:
 immutable class with fields(dataclass frozen=true)
 fields:
 id - str	Identify the case in reports and failures
 input-str	Input sent to the agent
 expected_output-str	Answer available only to the evaluator
 Note: restricting inputs and outputs to str initially so exact-match evaluation is straightforward

Agent interface:
 Agent.run(input:str)->str
 -It accepts a task input and returns the agent's response as a string.

Agents receive only the input, not the expected answer. This keeps
answer generation separate from correctness evaluation.
The runner will depend on this interface so different agent
implementations can be used without changing the runner.

Deterministic Mockagent
- uses a dictionary that maps input to answer strings.Repeated calls with the same
input return the same response.
The constructor copies the supplied dictionary. Changes to the
caller's dictionary therefore do not alter an existing agent's
configuration.
If an input has no configured response, `run` raises `KeyError`.
The runner will later record this as an execution error rather than
an incorrect answer.

Exact MAtch
exact_match(actual: str, expected: str) -> bool
compares strings without normalization. Case and whitespace differences fail; identical strings, including two empty strings, pass. Evaluation is separate from agent execution.