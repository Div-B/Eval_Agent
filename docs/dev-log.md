Initial setup:
-Created the Python package and development configuration.
-Verified the package import test.
-Verified mypy.

Next task: define benchmark and agent contracts.

Created the benchmark class passed the inital test
Next task :agent interference.

Agent interface
Implemented
- Agent protocol with run(input: str) -> str.
- Implemented MockAgent using a copied response dictionary.
- Added tests for configured responses, unknown inputs,
  configuration copying, and repeated calls.

Verification
- pytest passed.
- mypy passed for src and tests.

### Notes
- Protocol describes an interface without requiring explicit inheritance.
- Copying the dictionary prevents later changes to the caller's
  dictionary from changing the agent's responses.
- Type hints support static checking but do not enforce types at runtime.
- Checking tests with mypy can catch incorrect constructor arguments.

Next task
- Implement an exact-match evaluator.

Exact Match evaluator
 Implemented
 exact_match(actual: str, expected: str)-> bool
 - added test cases for whitespace empty, string, case difference
 Verification
- pytest passed.
- mypy passed for src and tests.

Next Task :designing runner results.