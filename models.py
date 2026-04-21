from pydantic import BaseModel
from typing import List


class ExplanationOutput(BaseModel):
    topic: str
    simple_explanation: str
    key_points: List[str]


class QuizOutput(BaseModel):
    questions: List[str]


class EvaluationOutput(BaseModel):
    score: str
    feedback: str
    mistakes: List[str]