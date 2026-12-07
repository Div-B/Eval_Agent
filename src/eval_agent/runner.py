from eval_agent.agent import Agent
from eval_agent.benchmark import BenchmarkCase
from eval_agent.results import CaseResult
from eval_agent.evaluators.exact_match import exact_match

def run_case(case: BenchmarkCase, agent: Agent) -> CaseResult:
    try:
        actual_output = agent.run(case.input)
    except Exception as error:
        return(CaseResult(case.id,case.expected_output,"error",None,f"{type(error).__name__}: {error}"))
    matches = exact_match(actual_output,case.expected_output)
    if matches is True:
        return(CaseResult(case.id,case.expected_output,"passed",actual_output,None))
    else:
        return( CaseResult(case.id,case.expected_output,"failed",actual_output,None))

def run_benchmark(cases: list[BenchmarkCase],agent: Agent) -> list[CaseResult]:
    results : list[CaseResult] = []
    for case in cases:
        results.append(run_case(case,agent))
    return results