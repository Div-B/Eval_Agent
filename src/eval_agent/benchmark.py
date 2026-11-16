from dataclasses import dataclass

@dataclass(frozen=True)
class BenchmarkCase:
    id: str
    input: str
    expected_output: str
