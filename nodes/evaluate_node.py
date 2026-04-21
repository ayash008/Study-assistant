import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from models import EvaluationOutput
from prompts import EVALUATE_PROMPT

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY", "")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)


def evaluate_node(state):
    print("\n=== NOW WRITE YOUR OWN ANSWERS ===")

    state.student_answers = []

    for i, question in enumerate(state.questions, 1):
        print(f"\nQuestion {i}: {question}")
        answer = input("Your answer: ")
        state.student_answers.append(answer)

    structured_llm = llm.with_structured_output(EvaluationOutput)

    joined_questions = "\n".join(
        [f"{i + 1}. {q}" for i, q in enumerate(state.questions)]
    )
    joined_answers = "\n".join(
        [f"{i + 1}. {a}" for i, a in enumerate(state.student_answers)]
    )

    result = structured_llm.invoke(
        f"{EVALUATE_PROMPT}\n\nQuestions:\n{joined_questions}\n\nStudent answers:\n{joined_answers}"
    )

    state.score = result.score
    state.feedback = result.feedback
    state.mistakes = result.mistakes
    return state