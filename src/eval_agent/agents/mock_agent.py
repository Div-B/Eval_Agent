class MockAgent:

    def __init__(self, responses: dict[str, str]) -> None:
        #store a copy of responses on this instance
        self._responses = responses.copy()

    def run(self, input: str) -> str:
        #lookup and return response for this input
        return self._responses[input]