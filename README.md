# Release Note Writer

An AI-powered application that transforms technical Git commit messages into clear, structured and user-friendly software release notes.

Built using Python, Streamlit, Ollama, Llama 3.2 and Pydantic.

## Overview

Software developers often write technical Git commit messages that are difficult for non-technical users to understand.

Release Note Writer simplifies this process by analysing commit messages with a local Large Language Model (LLM) and generating structured release notes.

The application organizes changes into three categories:

- New Features
- Bug Fixes
- Improvements

It also identifies unclear or suspicious commit messages and supports exporting the generated release notes in Markdown and JSON formats.

## Features

- AI-powered release note generation.
- Local LLM integration using Ollama and Llama 3.2.
- Automatic categorization of commit messages.
- Structured output using Pydantic models.
- Input validation and error handling.
- Detection and exclusion of certain suspicious instruction-like messages.
- Handling of unclear or unsupported commits.
- Duplicate category merging.
- Markdown and JSON export.
- Automated testing using Pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core application logic |
| Streamlit | User interface |
| Ollama | Local LLM runtime |
| Llama 3.2 (3B) | AI text generation |
| Pydantic | Output validation and data modelling |
| JSON | Structured data representation |
| Pytest | Automated testing |
| Git and GitHub | Version control and source management |

## Application Workflow

1. The user enters Git commit messages.
2. The application validates the input.
3. Empty, unclear and suspicious messages are handled.
4. Supported commit messages are passed to the Llama model.
5. The model generates structured release note data.
6. Pydantic validates the generated response.
7. Duplicate categories and placeholder entries are handled.
8. The application displays the release notes.
9. Users can download the output as Markdown or JSON.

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
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd release-note-writer
```

Replace the placeholder with the actual repository URL.

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and run the Llama model

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull llama3.2:3b
```

Make sure the Ollama service is running.

### 5. Start the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The current test suite covers:

- Empty commit input.
- Invalid input types.
- Non-string commit messages.
- Unclear commit messages.
- Suspicious instruction-like messages.
- Valid release note generation.
- Removal of placeholder AI output.

## Output Formats

The application supports two export formats:

- **Markdown (.md):** Suitable for documentation and release announcements.
- **JSON (.json):** Suitable for structured data processing and integration.

## Limitations

- The current implementation recognizes `feat`, `fix`, `perf` and `refactor` commit prefixes.
- The local Llama model must be available through Ollama.
- AI-generated output may require human review.
- Suspicious-message detection uses a limited set of pattern checks. It is not a complete prompt-injection security solution.
- The current application is designed as a prototype and does not include GitHub repository API integration.

## Future Improvements

- Support direct GitHub repository integration.
- Add version and release date management.
- Support more commit conventions.
- Improve prompt-injection resistance.
- Add more LLM providers for hosted deployment.
- Include downloadable PDF release notes.

## Author

Developed as an individual Generative AI technical assessment project.

## Project Status

Prototype development and automated testing completed. Public deployment and final documentation verification are pending.
