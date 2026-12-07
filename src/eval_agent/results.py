from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class CaseResult:
    case_id: str
    expected_output: str
    status: Literal["passed", "failed", "error"]
    actual_output: str | None
    error_message: str | None