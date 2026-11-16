from eval_agent.benchmark import BenchmarkCase

def test_benchmark_case_stores_given_values() -> None:
    case = BenchmarkCase(
        id="addition-001",
        input="What is 2 + 2?",
        expected_output="4",
    )
    assert case.id == "addition-001"
    assert case.input == "What is 2 + 2?"
    assert case.expected_output == "4"
