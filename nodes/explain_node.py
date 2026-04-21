import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from models import ExplanationOutput
from prompts import EXPLAIN_PROMPT

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY", "")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)


def explain_node(state):
    structured_llm = llm.with_structured_output(ExplanationOutput)

    result = structured_llm.invoke(
        f"{EXPLAIN_PROMPT}\n\nTopic: {state.topic}"
    )

    state.simple_explanation = result.simple_explanation
    state.key_points = result.key_points
    return state