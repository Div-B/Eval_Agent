from eval_agent.agents.mock_agent import MockAgent
import pytest

def test_MockAgent_returns_configured_response()-> None:
    agent = MockAgent({"Hello":"Hi"})
    assert agent.run("Hello") == "Hi"

def test_MockAgent_keyerror()->None:
    agent = MockAgent({"Hello":"Hi"})
    with pytest.raises(KeyError):
        agent.run("unknown")
def test_MockAgent_configuration_copy() ->None:
    responses = {"Hello":"Hi"}
    agent = MockAgent(responses)
    responses["Hello"] = "changed"
    assert agent.run("Hello") == "Hi"
def test_MockAgent_repeated_calls()->None:
    agent = MockAgent({"Hello":"Hi"})
    assert agent.run("Hello") == "Hi"
    assert agent.run("Hello") == "Hi"