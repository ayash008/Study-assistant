import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from models import QuizOutput
from prompts import QUIZ_PROMPT

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY", "")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)


def quiz_node(state):
    structured_llm = llm.with_structured_output(QuizOutput)

    result = structured_llm.invoke(
        f"{QUIZ_PROMPT}\n\nTopic: {state.topic}\n\nExplanation: {state.simple_explanation}"
    )

    state.questions = result.questions
    return state