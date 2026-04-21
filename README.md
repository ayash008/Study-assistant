# AI Study Assistant

This project is a mini agent system built with LangGraph and Gemini API.

## What it does
The system:
1. explains a topic in simple language,
2. generates exam-style questions,
3. evaluates student answers.

## Technologies
- Python
- LangGraph
- Google Gemini API
- Pydantic
- python-dotenv

## Pipeline
- Explain Node
- Quiz Node
- Evaluate Node

## Structured Outputs
The project uses Pydantic models for all LLM responses.

## Output
The final result is saved to `output/result.json`.

## Example Topic
HashMap in Java


python3 main.py