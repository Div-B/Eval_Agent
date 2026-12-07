from eval_agent.results import CaseResult

def test_passed_result()->None:
    result = CaseResult(
        case_id="test",
        expected_output ="output",
        status ="passed",
        actual_output ="output",
        error_message= None,
    )
    assert result.status == "passed"
    assert result.error_message is None


def test_error_result () ->None:
    result = CaseResult(
        case_id="test",
        expected_output ="output",
        status ="error",
        actual_output = None,
        error_message= "No Response",
    )
    assert result.status == "error"
    assert result.error_message
    assert result.actual_output is None