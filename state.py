from pydantic import BaseModel, Field
from typing import List


class AgentState(BaseModel):
    topic: str = ""
    student_answers: List[str] = Field(default_factory=list)

    simple_explanation: str = ""
    key_points: List[str] = Field(default_factory=list)
    questions: List[str] = Field(default_factory=list)

    score: str = ""
    feedback: str = ""
    mistakes: List[str] = Field(default_factory=list)