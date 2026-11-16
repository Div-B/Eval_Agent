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