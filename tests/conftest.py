"""Test configuration and fixtures for Perplexity API Client tests."""

import pytest
import os
from unittest.mock import Mock, patch
from perplexity_api import PerplexityClient, PerplexityConfig


@pytest.fixture
def mock_api_key():
    """Provide a mock API key for testing."""
    return "test-api-key-12345"


@pytest.fixture
def mock_response():
    """Provide a mock API response."""
    return {
        "id": "test-id",
        "object": "chat.completion",
        "created": 1234567890,
        "model": "sonar-pro",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": "This is a test response."
                },
                "finish_reason": "stop"
            }
        ],
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 20,
            "total_tokens": 30
        }
    }


@pytest.fixture
def mock_stream_response():
    """Provide mock streaming response chunks."""
    return [
        {
            "choices": [
                {
                    "delta": {"content": "This "},
                    "index": 0
                }
            ]
        },
        {
            "choices": [
                {
                    "delta": {"content": "is "},
                    "index": 0
                }
            ]
        },
        {
            "choices": [
                {
                    "delta": {"content": "a test."},
                    "index": 0
                }
            ]
        }
    ]


@pytest.fixture
def client_with_mock_key(mock_api_key):
    """Provide a PerplexityClient instance with mock API key."""
    return PerplexityClient(api_key=mock_api_key)


@pytest.fixture
def mock_requests_session():
    """Provide a mock requests session."""
    with patch('perplexity_api.perplexity_client.requests.Session') as mock_session:
        yield mock_session.return_value


@pytest.fixture(autouse=True)
def clear_env_vars():
    """Clear environment variables before each test."""
    original_key = os.environ.get('PERPLEXITY_API_KEY')
    if 'PERPLEXITY_API_KEY' in os.environ:
        del os.environ['PERPLEXITY_API_KEY']
    
    yield
    
    # Restore original value if it existed
    if original_key is not None:
        os.environ['PERPLEXITY_API_KEY'] = original_key


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "integration: mark test as integration test requiring API key"
    )


def pytest_collection_modifyitems(config, items):
    """Skip integration tests if no API key is provided."""
    if not os.environ.get('PERPLEXITY_API_KEY'):
        skip_integration = pytest.mark.skip(reason="No PERPLEXITY_API_KEY provided")
        for item in items:
            if "integration" in item.keywords:
                item.add_marker(skip_integration)
