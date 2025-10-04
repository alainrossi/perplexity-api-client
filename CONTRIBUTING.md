# Contributing to Perplexity API Client

We welcome contributions to the Perplexity API Client! This document provides guidelines for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Testing](#testing)
- [Code Style](#code-style)
- [Submitting Changes](#submitting-changes)
- [Reporting Issues](#reporting-issues)

## Code of Conduct

This project adheres to a code of conduct that we expect all contributors to follow. Please be respectful and professional in all interactions.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/perplexity-api-client.git
   cd perplexity-api-client
   ```

## Development Setup

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install development dependencies**:
   ```bash
   pip install -e .[dev]
   ```

3. **Set up pre-commit hooks** (optional but recommended):
   ```bash
   pre-commit install
   ```

## Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the guidelines below
3. **Write or update tests** for your changes
4. **Update documentation** if necessary
5. **Run the test suite** to ensure everything works

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=perplexity_api --cov-report=html

# Run specific test file
pytest tests/test_specific.py

# Run tests with verbose output
pytest -v
```

### Writing Tests

- Place tests in the `tests/` directory
- Use descriptive test names that explain what is being tested
- Follow the existing test patterns and structure
- Include both positive and negative test cases
- Mock external API calls to avoid dependency on actual API

Example test structure:
```python
import pytest
from perplexity_api import PerplexityClient, PerplexityAPIError

def test_client_initialization():
    """Test that client initializes correctly with API key."""
    client = PerplexityClient(api_key="test-key")
    assert client.api_key == "test-key"

def test_client_missing_api_key():
    """Test that client raises error when API key is missing."""
    with pytest.raises(ValueError, match="API key is required"):
        PerplexityClient()
```

## Code Style

This project follows strict code style guidelines:

### Python Code Style

- **Formatting**: Use [Black](https://black.readthedocs.io/) for code formatting
- **Linting**: Use [Flake8](https://flake8.pycqa.org/) for linting
- **Type Hints**: Use type hints for all functions and methods
- **Docstrings**: Use Google-style docstrings for all public functions and classes

### Running Code Quality Checks

```bash
# Format code with Black
black .

# Check formatting
black --check .

# Run linting
flake8 .

# Type checking
mypy perplexity_api/

# Security linting
bandit -r perplexity_api/

# Run all checks
black . && flake8 . && mypy perplexity_api/ && bandit -r perplexity_api/
```

### Code Style Guidelines

1. **Line Length**: Maximum 100 characters
2. **Imports**: 
   - Group imports: standard library, third-party, local
   - Use absolute imports when possible
   - Sort imports alphabetically within groups
3. **Naming**:
   - Use `snake_case` for functions and variables
   - Use `PascalCase` for classes
   - Use `UPPER_CASE` for constants
4. **Documentation**:
   - All public functions and classes must have docstrings
   - Use type hints for all function parameters and return values
   - Include examples in docstrings when helpful

Example function with proper style:
```python
def ask_question(
    client: PerplexityClient,
    question: str,
    model: Optional[str] = None,
    timeout: int = 30
) -> str:
    """
    Ask a question using the Perplexity API.
    
    Args:
        client: The Perplexity client instance
        question: The question to ask
        model: Optional model to use (defaults to client's default)
        timeout: Request timeout in seconds
        
    Returns:
        The response text from the API
        
    Raises:
        PerplexityAPIError: If the API request fails
        
    Example:
        >>> client = PerplexityClient(api_key="your-key")
        >>> response = ask_question(client, "What is Python?")
        >>> print(response)
    """
    # Implementation here
    pass
```

## Submitting Changes

1. **Ensure all tests pass**:
   ```bash
   pytest
   ```

2. **Ensure code quality checks pass**:
   ```bash
   black --check .
   flake8 .
   mypy perplexity_api/
   ```

3. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add feature: description of your changes"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request**:
   - Go to the GitHub repository
   - Click "New Pull Request"
   - Select your feature branch
   - Provide a clear title and description
   - Reference any related issues

### Pull Request Guidelines

- **Title**: Use a clear, descriptive title
- **Description**: Explain what changes you made and why
- **Testing**: Describe how you tested your changes
- **Documentation**: Update documentation if needed
- **Breaking Changes**: Clearly mark any breaking changes

## Reporting Issues

When reporting issues, please include:

1. **Environment Information**:
   - Python version
   - Package version
   - Operating system

2. **Clear Description**:
   - What you expected to happen
   - What actually happened
   - Steps to reproduce the issue

3. **Code Examples**:
   - Minimal code example that reproduces the issue
   - Any relevant error messages or stack traces

4. **Additional Context**:
   - Any other relevant information

### Issue Templates

Use the provided issue templates when available:
- **Bug Report**: For reporting bugs
- **Feature Request**: For suggesting new features
- **Question**: For asking questions about usage

## Development Workflow

1. **Check existing issues** to see if your idea/bug has been discussed
2. **Create an issue** for new features or bugs (if one doesn't exist)
3. **Fork and clone** the repository
4. **Create a feature branch** from `main`
5. **Make your changes** following the guidelines
6. **Test your changes** thoroughly
7. **Submit a pull request** with a clear description

## Release Process

Releases are handled by maintainers:

1. Update version numbers in relevant files
2. Update CHANGELOG.md with new changes
3. Create a new release on GitHub
4. GitHub Actions will automatically publish to PyPI

## Getting Help

- **Documentation**: Check the README and code comments
- **Issues**: Search existing issues for similar problems
- **Discussions**: Use GitHub Discussions for questions
- **Email**: Contact maintainers for sensitive issues

## Recognition

Contributors will be recognized in:
- GitHub contributors list
- Release notes for significant contributions
- README acknowledgments section (for major contributions)

Thank you for contributing to Perplexity API Client!
