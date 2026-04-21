import json
import os

from nodes.explain_node import explain_node
from nodes.quiz_node import quiz_node
from nodes.evaluate_node import evaluate_node
from state import AgentState


def main():
    os.makedirs("output", exist_ok=True)

    with open("data/input.txt", "r", encoding="utf-8") as f:
        topic = f.read().strip()

    state = AgentState(topic=topic)

  
    state = explain_node(state)

    print("\n=== SIMPLE EXPLANATION ===")
    print(state.simple_explanation)

    print("\n=== KEY POINTS ===")
    for point in state.key_points:
        print("-", point)

    input("\nPress Enter to continue to questions...")

  
    state = quiz_node(state)

    print("\n=== QUESTIONS ===")
    for i, question in enumerate(state.questions, 1):
        print(f"{i}. {question}")

    input("\nPress Enter to start answering...")

   
    state = evaluate_node(state)

    print("\n=== EVALUATION ===")
    print("Score:", state.score)
    print("Feedback:", state.feedback)
    print("Mistakes:")
    for mistake in state.mistakes:
        print("-", mistake)

    with open("output/result.json", "w", encoding="utf-8") as f:
        json.dump(state.model_dump(), f, ensure_ascii=False, indent=2)

    print("\nResult saved to output/result.json")


if __name__ == "__main__":
    main()