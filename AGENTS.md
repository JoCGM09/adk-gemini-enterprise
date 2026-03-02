# AGENTS.md

Welcome to the `demo-adk-oracle` repository. This file contains critical instructions, architectural guidelines, and project standards for all AI coding agents (and human developers) operating in this codebase. 

**CRITICAL:** You must read and strictly adhere to this document before making any modifications to the repository.

## 1. Meta-Rules & IDE Configurations
Before generating code or modifying existing logic, always check for the presence of specific IDE or AI assistant rules. If they exist, they take precedence or must be merged with these guidelines:
- `.cursor/rules/` (Directory containing specific Cursor rules)
- `.cursorrules` (File containing global Cursor rules)
- `.github/copilot-instructions.md` (GitHub Copilot custom instructions)

## 2. Tech Stack & Environment
- **Language:** Python 3.x
- **Framework:** Google Agent Development Kit (ADK) (`google.adk.agents`)
- **Environment:** A local virtual environment is located at `venv/`. Always ensure you are operating within the context of this environment or that dependencies are properly managed.
- **Main Source:** `internaldb_assistant/`

## 3. Build, Lint, and Format Commands
Maintaining code quality is non-negotiable. Use the following commands to ensure your code aligns with project standards.

### Formatting (Black/Ruff)
Ensure all code is formatted before finalizing your task:
```bash
black .
# or
ruff format .
```

### Linting (Ruff/Flake8)
Check for unused imports, undefined variables, and styling issues:
```bash
ruff check .
```

## 4. Testing Guidelines (Pytest)
This project uses `pytest` for all unit and integration testing. Test-Driven Development (TDD) is highly encouraged. When adding new agents or tools, write tests concurrently.

### Running Tests
- **Run all tests in the project:**
  ```bash
  pytest
  ```
- **Run tests in a specific file:**
  ```bash
  pytest path/to/test_file.py
  ```
- **Run a single specific test function:**
  ```bash
  pytest path/to/test_file.py::test_function_name
  ```
- **Run tests with standard output (useful for debugging LLM prompt issues):**
  ```bash
  pytest -s -v
  ```

## 5. Code Style & Architecture

### Python Standards
- **PEP-8:** Strictly follow PEP-8 conventions. Maximum line length is 88 characters.
- **Typing:** Use the `typing` module for *all* function signatures. Every function/method must have argument type hints and a return type hint.
- **Naming Conventions:**
  - Variables, functions, methods, modules: `snake_case` (e.g., `root_agent`, `process_query()`).
  - Classes: `PascalCase` (e.g., `DatabaseAssistant`).
  - Constants: `UPPER_SNAKE_CASE` (e.g., `MAX_RETRIES`).

### Imports
Organize imports into three distinct sections, separated by a single blank line:
1. Standard library imports (e.g., `os`, `typing`)
2. Third-party imports (e.g., `google.adk`, `pytest`)
3. Local application/library specific imports (e.g., `from internaldb_assistant import agent`)

### Error Handling & Logging
- **No Bare Exceptions:** Never use `except:` or `except Exception:`. Always catch the most specific exception possible (e.g., `ValueError`, `adk.exceptions.GoogleAPIError`).
- **Logging:** Prefer Python's `logging` module over `print()` statements for production logic. Include contextual information (like the current agent state or user ID) in error logs to aid debugging.

## 6. Google ADK Best Practices
When building or modifying agents using `google.adk.agents.llm_agent.Agent`:

### Agent Definitions
- **Explicit Instructions:** The `description` and `instruction` parameters must be highly specific, clear, and unambiguous. Avoid vague prompts. 
- **Modularity:** Keep agent definitions separate from heavy business logic or tool implementations. Tools should be defined as standalone Python functions and passed to the agent.
- **Model Selection:** Use the appropriate model for the task (e.g., `gemini-2.5-flash` for fast, general reasoning, as currently defined in `agent.py`).

### Context & State Management
- Follow ADK paradigms for passing context. Do not rely on global variables for conversation memory or state.
- Ensure any database connections or external clients are properly initialized and passed as dependencies rather than hardcoded within agent tools.

## 7. Standard Workflow for AI Agents
When assigned a task in this repository, follow this execution loop:
1. **Understand:** Read `internaldb_assistant/__init__.py` and `internaldb_assistant/agent.py` to grasp the current topology. Read this `AGENTS.md` file completely.
2. **Plan:** Outline your changes. Identify if new tests are needed.
3. **Implement:** Write the code following the style guidelines above.
4. **Test:** Run the specific `pytest` command for the module you modified. If adding a feature, write a test for it.
5. **Lint:** Run the linting/formatting commands to ensure PEP-8 compliance.

Failure to follow these instructions will result in rejected code modifications.