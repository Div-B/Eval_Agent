from eval_agent.benchmark import BenchmarkCase
from eval_agent.agents.mock_agent import MockAgent
from eval_agent.runner import run_case ,run_benchmark

def test_run_case_success_output() -> None:
    case = BenchmarkCase(
        id="addition-001",
        input="2 + 2?",
        expected_output="4",
    )
    agent = MockAgent({"2 + 2?":"4"})
    result = run_case(case,agent)
    assert result.case_id == case.id
    assert result.status == "passed"
    assert result.error_message is None
    assert result.expected_output == "4"
    assert result.actual_output == "4"

def test_run_case_fail_output() -> None:
    case = BenchmarkCase(
        id="addition-001",
        input="2 + 2?",
        expected_output="4",
    )
    agent = MockAgent({"2 + 2?":"5"})
    result = run_case(case,agent)
    assert result.case_id == case.id
    assert result.status == "failed"
    assert result.error_message is None
    assert result.expected_output == "4"
    assert result.actual_output == "5"

def test_run_case_error_output() -> None:
    case = BenchmarkCase(
        id="addition-001",
        input="2 + 2?",
        expected_output="4",
    )
    agent = MockAgent({})
    result = run_case(case,agent)
    assert result.case_id == case.id
    assert result.status == "error"
    assert result.error_message
    assert result.expected_output == "4"
    assert result.actual_output is None

def test_run_empty_benchmark()-> None:
    results = run_benchmark([], MockAgent({}))
    assert results == []

def test_continuation_after_error() -> None:
    case0 = BenchmarkCase(
        id="001",
        input="2 + 2?",
        expected_output="4",
    )
    case1 = BenchmarkCase(
        id="002",
        input="2 + 3?",
        expected_output="5",
    )
    cases: list[BenchmarkCase] = [case0, case1]
    agent = MockAgent({"2 + 3?":"5"})
    results = run_benchmark(cases,agent)
    assert len(results) == 2
    assert results[0].case_id == "001"
    assert results[0].status == "error"
    assert results[1].case_id == "002"
    assert results[1].status == "passed"