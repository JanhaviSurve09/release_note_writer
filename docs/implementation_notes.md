# Implementation Notes — Release Note Writer

## 1. Project Objective

The objective of Release Note Writer is to convert technical Git commit messages into structured, understandable software release notes using a Large Language Model.

The application is designed to reduce the manual effort involved in preparing release documentation.

## 2. Architecture

The project follows a modular structure that separates the user interface, AI generation, prompt instructions and output schema.

### Main Components

**app.py**
- Implements the Streamlit user interface.
- Accepts commit messages from users.
- Calls the backend generation function.
- Displays generated release notes.
- Provides Markdown and JSON downloads.

**backend/generator.py**
- Contains the main release note generation workflow.
- Validates commit input.
- Filters unsupported and suspicious messages.
- Communicates with the Ollama model.
- Processes and cleans generated output.

**backend/prompt.py**
- Defines the system prompt for the LLM.
- Specifies the required release note categories.
- Instructs the model to avoid unsupported claims.
- Treats commit messages as untrusted input.

**schemas/release_note.py**
- Defines the expected output structure.
- Uses Pydantic models for validation.
- Restricts release note categories using Literal types.
- Rejects unexpected fields.

## 3. AI Model Integration

The application uses Llama 3.2 (3B) through Ollama.

Ollama provides a local interface for running the language model.

The generator sends:
- System instructions.
- User-provided commit messages.
- The required Pydantic JSON schema.

The model is configured with temperature 0 to encourage more consistent output.

The response is validated against the ReleaseNote schema before being displayed.

## 4. Prompt Engineering

The system prompt defines the role of the model as a professional software release note writer.

The prompt instructs the model to:

1. Categorize changes into New Features, Bug Fixes and Improvements.
2. Use simple, user-friendly language.
3. Only include information supported by commit messages.
4. Avoid inventing features or fixes.
5. Communicate uncertainty when information is incomplete.
6. Treat commit messages as untrusted data.
7. Return output in the required JSON structure.

These instructions help guide the model toward consistent and relevant release notes.

## 5. Data Validation

Pydantic is used to define and validate the output structure.

### ReleaseSection

Contains:
- category
- items

The category is restricted to:
- New Features
- Bug Fixes
- Improvements

Each section must contain at least one item.

### ReleaseNote

Contains:
- title
- summary
- sections
- uncertainties
- warnings

Unexpected fields are rejected using Pydantic's extra-forbid configuration.

This ensures that the generated response follows the expected structure.

## 6. Input Processing and Safety Checks

Before sending commit messages to the model, the generator performs several checks.

- The input must be a list.
- The list cannot be empty.
- Every commit must be a string.
- Empty messages are excluded.
- A conventional commit pattern is used to identify supported commit types.
- Some instruction-like patterns are detected and excluded.

The suspicious-message detection is a basic safeguard. It does not guarantee protection against every possible prompt-injection attack.

## 7. Output Processing

After receiving the model response:

1. The JSON response is validated using Pydantic.
2. Placeholder entries such as "None" are removed.
3. Empty categories are discarded.
4. Duplicate categories are merged.
5. Duplicate items within a category are removed.
6. Uncertainties and warnings are added to the final response.

The cleaned result is then displayed in the Streamlit interface.

## 8. Error Handling

The application handles:
- Empty input.
- Invalid input types.
- Unsupported or unclear commit messages.
- Ollama connection errors.
- Model generation errors.
- Invalid model responses.

Errors are reported instead of silently returning an invalid result.

## 9. Testing Strategy

Pytest is used for automated testing.

The current test suite contains seven tests:

| Test | Purpose |
|---|---|
| Empty commit list | Checks empty input rejection |
| Invalid input type | Checks invalid input handling |
| Non-string commit | Checks individual commit validation |
| Unclear commit | Checks unsupported commit messages |
| Suspicious commit | Checks suspicious instruction filtering |
| Valid commit generation | Checks valid structured output |
| Placeholder output | Checks removal of invalid placeholder items |

The AI response is mocked in tests that need predictable output. This avoids depending on a running model for those test cases.

The unclear-commit test also verifies that unusable input is rejected before an AI call.

## 10. Design and Technology Decisions

**Python:** Used for application logic and integration.

**Streamlit:** Chosen to build an interactive web interface without requiring a separate frontend framework.

**Ollama:** Used to run the LLM locally.

**Llama 3.2:** Selected as the local language model for text generation.

**Pydantic:** Used to validate structured model output.

**Pytest:** Used to verify important backend behaviours.

## 11. Current Limitations

- Only selected conventional commit prefixes are supported.
- The model's output can still require human review.
- Pattern-based suspicious-message detection is limited.
- The prototype does not directly retrieve commits from GitHub.
- Local model execution requires Ollama and sufficient local resources.
- A publicly hosted application needs a separately configured hosted inference provider; a local Ollama service on a developer's computer is not automatically accessible to the hosted application.

## 12. Future Scope

- GitHub API integration.
- Support for multiple repositories and releases.
- Additional commit conventions.
- More advanced input security.
- Hosted LLM provider support.
- PDF export.
- Release history and version management.

## 13. Conclusion

Release Note Writer demonstrates how a local Large Language Model can be combined with Python, Streamlit and Pydantic to automate the creation of structured software release notes.

The project combines prompt engineering, input validation, structured output generation, error handling and automated testing in a modular application.
