from eval_agent.evaluators.exact_match import exact_match

def test_exact_match_returns_true_for_identical_str()->None:
    result = exact_match("4","4")
    assert result is True

def test_exact_match_returns_false_for_nonidentical_str()->None:
    result = exact_match("5","4")
    assert result is False

def test_exact_match_returns_false_for_nonidentical_case()->None:
    result = exact_match("Hello","hello")
    assert result is False

def test_exact_match_returns_false_for_whitespace()->None:
    result = exact_match("hello","hello ")
    assert result is False
    result = exact_match(" hello","hello")
    assert result is False

def test_exact_match_returns_true_empty_str()->None:
    result = exact_match("","")
    assert result is True