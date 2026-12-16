# Release Note Writer

An AI-powered application that transforms technical Git commit messages into clear, structured and user-friendly software release notes.

Built using Python, Streamlit, Groq API, Ollama and Pydantic.

## Live Application

Try Release Note Writer here: https://release-note-writer.streamlit.app


## Overview

Software developers often write technical Git commit messages that are difficult for non-technical users to understand.

Release Note Writer simplifies this process by analysing commit messages using an AI language model and generating structured release notes.

The application organizes changes into four categories:

- New Features
- Bug Fixes
- Improvements
- Documentation

It also handles unclear and suspicious commit messages, validates AI-generated responses and supports exporting release notes in Markdown and JSON formats.

## Features

- AI-powered release note generation.
- Groq API integration for hosted AI generation.
- Local LLM support using Ollama and Llama 3.2.
- Automatic categorization of commit messages.
- Structured output using Pydantic models.
- Input validation and error handling.
- Detection and exclusion of suspicious instruction-like messages.
- Handling of unclear or unsupported commits.
- Duplicate category merging.
- Removal of placeholder AI-generated items.
- Markdown and JSON export.
- Automated testing using Pytest.
- Detection of vague commit descriptions and requests for clarification.
- Separate categorization of documentation changes.
- Improved handling of ambiguous and unsupported commits.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core application logic |
| Streamlit | User interface |
| Groq API | Hosted AI text generation |
| GPT-OSS-20B | AI model used through Groq |
| Ollama | Local LLM runtime |
| Llama 3.2 (3B) | Local AI model |
| Pydantic | Output validation and data modelling |
| JSON | Structured data representation |
| Pytest | Automated testing |
| Git and GitHub | Version control and source management |

## Application Workflow

1. The user enters Git commit messages.
2. The application validates the input.
3. Empty, suspicious and vague messages are handled or flagged for clarification.
4. Supported commit messages are passed to the configured AI provider.
5. The AI model generates release note content.
6. The response is normalized into the expected structure when necessary.
7. Pydantic validates the generated response.
8. Duplicate categories and placeholder entries are handled.
9. The application displays the generated release notes.
10. Users can download the output as Markdown or JSON.

## AI Provider Configuration

The application supports two AI providers:

**Groq API**
- Used for hosted deployment.
- Uses the `openai/gpt-oss-20b` model.
- Requires a `GROQ_API_KEY` secret.

**Ollama**
- Supports local AI generation.
- Uses the `llama3.2:3b` model.
- Requires Ollama to be installed and running locally.

The hosted Streamlit application uses Groq because it cannot access the Ollama service running on a user's personal computer.

Never commit API keys or other secrets to GitHub.

## Project Structure

```text
release-note-writer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── backend/
│   ├── __init__.py
│   ├── generator.py
│   ├── prompt.py
│   ├── validator.py
│   └── model.py
│
├── schemas/
│   ├── __init__.py
│   └── release_note.py
│
├── tests/
│   ├── __init__.py
│   └── test_generator.py
│
├── data/
│   └── sample_commits.json
│
└── docs/
    └── implementation_notes.md

