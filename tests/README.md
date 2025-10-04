# Test suite for Perplexity API Client

This directory contains the test suite for the Perplexity API Client.

## Running Tests

```bash
# Install test dependencies
pip install -e .[test]

# Run all tests
pytest

# Run with coverage
pytest --cov=perplexity_api --cov-report=html

# Run specific test file
pytest tests/test_client.py

# Run with verbose output
pytest -v
```

## Test Structure

- `test_client.py`: Tests for the main PerplexityClient class
- `test_config.py`: Tests for configuration management
- `test_models.py`: Tests for data models and enums
- `test_integration.py`: Integration tests (require API key)

## Writing Tests

When writing tests, please:

1. Use descriptive test names
2. Mock external API calls
3. Test both success and error cases
4. Follow existing patterns
5. Include docstrings for complex tests

## Test Environment

Set the following environment variable for integration tests:

```bash
export PERPLEXITY_API_KEY="your-test-api-key"
```

Note: Integration tests are optional and will be skipped if no API key is provided.
