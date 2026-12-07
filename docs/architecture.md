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

Evalation results
CaseResult records the case ID, expected output, actual output,
status, and error message.

- passed: The actual output exactly matches the expected output.
- failed: The agent returned an answer that does not match.
- error: The agent raised an exception. Actual output is None,
  and the error message includes the exception type and description.

Passed and failed results have no error message.

Evaluation runner
run_case sends only the benchmark input to the agent, then evaluates
its response using exact_match.

Only agent execution is inside the exception handler. Evaluation
errors propagate rather than being recorded as agent errors.

run_benchmark executes cases sequentially and returns one result
per case in input order. An empty dataset returns an empty list.
An agent error is recorded without preventing later cases from running.

The runner does not load files, print results, or serialize JSON.