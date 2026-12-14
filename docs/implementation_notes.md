# Implementation Notes — Release Note Writer

## 1. Project Objective

Release Note Writer is an AI-powered application that converts technical Git commit messages into clear, structured and user-friendly software release notes.

The objective is to reduce the manual effort involved in preparing release documentation while keeping the generated information grounded in the supplied commit messages.

## 2. Architecture

The project follows a modular architecture that separates the user interface, AI generation, prompt instructions, output schemas and testing.

### Main Components

**app.py**
- Implements the Streamlit user interface.
- Accepts Git commit messages from users.
- Calls the backend generation workflow.
- Displays generated release notes, uncertainties and warnings.
- Provides Markdown and JSON download options.

**backend/generator.py**
- Contains the main release note generation workflow.
- Validates and processes commit input.
- Detects and excludes certain suspicious or unsupported messages.
- Supports Groq and Ollama model providers.
- Processes, normalizes and cleans generated output.

**backend/prompt.py**
- Defines the system prompt for the language model.
- Specifies the required release note categories.
- Instructs the model to avoid unsupported claims.
- Treats commit messages as untrusted input.

**schemas/release_note.py**
- Defines the expected output structure.
- Uses Pydantic models for validation.
- Restricts release note categories using Literal types.
- Rejects unexpected fields.

**tests/**
- Contains automated tests for input validation, suspicious messages and output processing.

## 3. AI Model Integration

The application supports two AI providers.

### Groq — Hosted AI Generation

The deployed Streamlit application uses the Groq API for hosted inference.

- Model: `openai/gpt-oss-20b`
- Uses an OpenAI-compatible API client.
- Reads the API key from Streamlit Secrets.
- Allows the deployed application to generate release notes without requiring Ollama on the hosting server.

The API key is stored as a secret and is not included in the source code.

### Ollama — Local AI Generation

The application also supports local model execution through Ollama.

- Local model: `llama3.2:3b`
- Ollama provides the local interface for running the language model.
- Useful for development and testing without relying on a hosted API.

The selected provider generates a structured response that is processed by the backend before being displayed.

## 4. Prompt Engineering

The system prompt defines the role of the model as a professional software release note writer.

The prompt instructs the model to:

1. Categorize changes into New Features, Bug Fixes, Improvements and Documentation.
2. Use simple, user-friendly language.
3. Include only information supported by commit messages.
4. Avoid inventing features or fixes.
5. Communicate uncertainty when information is incomplete.
6. Treat commit messages as untrusted data.
7. Return output in the expected structured format.

These instructions help guide the model toward consistent and relevant release notes.

## 5. Data Validation

Pydantic is used to define and validate the output structure.

### ReleaseSection

Contains:
- category
- items

The supported categories are:
- New Features
- Bug Fixes
- Improvements
- Documentation

Each section must contain at least one item.

### ReleaseNote

Contains:
- title
- summary
- sections
- uncertainties
- warnings

Unexpected fields are rejected using Pydantic's extra-forbid configuration.

This helps ensure that generated responses follow the expected structure.

## 6. Input Processing and Safety Checks

Before processing commit messages, the generator performs several checks.

- The input must be a list.
- The list cannot be empty.
- Every commit must be a string.
- Empty messages are excluded.
- Supported conventional commit patterns are checked, including documentation commits.
- Vague commit descriptions such as "update flow" are flagged for clarification instead of being treated as confirmed changes.
- Certain instruction-like or suspicious patterns are detected and excluded.

The suspicious-message detection is a basic safeguard. It does not guarantee protection against every possible prompt-injection attack.

## 7. Output Processing

After receiving the model response, the generator processes the result.

1. The response is converted into the expected structure.
2. Category-based model responses are normalized when necessary.
3. The output is validated using Pydantic.
4. Placeholder entries such as "None" are removed.
5. Empty categories are discarded.
6. Duplicate categories are merged.
7. Duplicate items within a category are removed.
8. Uncertainties and warnings are retained in the final result.

The cleaned result is then displayed in the Streamlit interface.

## 8. Error Handling

The application handles:
- Empty input.
- Invalid input types.
- Non-string commit messages.
- Unsupported or unclear commit messages.
- Vague commit descriptions flagged for clarification.
- Suspicious instruction-like messages.
- AI provider connection errors.
- Model generation errors.
- Invalid model responses.

Errors and warnings are reported instead of silently returning an invalid result.

## 9. Testing Strategy

Pytest is used for automated testing.

The current test suite contains twelve tests:

| Test | Purpose |
|---|---|
| Empty commit list | Checks empty input rejection |
| Invalid input type | Checks invalid input handling |
| Non-string commit | Checks individual commit validation |
| Unclear commit | Checks unsupported commit messages |
| Suspicious commit | Checks suspicious instruction filtering |
| Valid commit generation | Checks valid structured output |
| Placeholder output | Checks removal of invalid placeholder items |
| Duplicate categories | Checks category merging |
| Category response normalization | Checks normalization of category-based AI responses |
| Vague commit detection | Checks whether generic descriptions are flagged for clarification |
| Documentation commit | Checks whether documentation changes receive the Documentation category |
| Detailed commit validation | Checks that meaningful commit descriptions are not incorrectly rejected |

The AI response is mocked in tests that need predictable output. This avoids depending on a running model for those test cases.

The unclear-commit test also verifies that unusable input is rejected before an AI call.

**Latest test result:** 9 tests passed.

## 10. Design and Technology Decisions

**Python:** Used for application logic and AI integration.

**Streamlit:** Used to build the interactive web interface.

**Groq API:** Provides hosted AI inference for the deployed application.

**Ollama:** Supports local model execution during development.

**Llama 3.2 (3B):** Used as the local language model.

**OpenAI-compatible client:** Used to communicate with the Groq API.

**Pydantic:** Used to validate structured model output.

**Pytest:** Used to verify important backend behaviours.

## 11. Deployment

The application is deployed using Streamlit Community Cloud.

The hosted application uses Groq for AI generation because a cloud deployment cannot automatically access an Ollama service running on a developer's local computer.

The Groq API key is configured through Streamlit Secrets rather than being hardcoded in the application.

The source code is maintained in a public GitHub repository.

## 12. Current Limitations

- Only selected conventional commit prefixes are supported.
- The model's output can still require human review.
- Pattern-based suspicious-message detection is limited.
- The prototype does not directly retrieve commits from GitHub.
- Local model execution requires Ollama and sufficient local resources.
- AI generation depends on the availability of the selected provider.
- The application does not currently maintain release history or version management.

## 13. Future Scope

- GitHub API integration for automatic commit retrieval.
- Support for multiple repositories and releases.
- Additional commit conventions.
- More advanced input security.
- Additional hosted LLM providers.
- PDF export.
- Release history and version management.

## 14. Conclusion

Release Note Writer demonstrates how Large Language Models can be combined with Python, Streamlit and Pydantic to automate the creation of structured software release notes.

The project combines prompt engineering, input validation, AI provider integration, structured output processing, error handling and automated testing in a modular application.
