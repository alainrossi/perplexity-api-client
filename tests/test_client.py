"""Tests for the main PerplexityClient class."""

import pytest
import json
from unittest.mock import Mock, patch, MagicMock
from perplexity_api import (
    PerplexityClient, 
    PerplexityAPIError, 
    PerplexityModel,
    Message,
    ChatCompletionRequest
)


class TestPerplexityClient:
    """Test cases for PerplexityClient class."""

    def test_client_initialization_with_api_key(self, mock_api_key):
        """Test client initialization with provided API key."""
        client = PerplexityClient(api_key=mock_api_key)
        assert client.api_key == mock_api_key
        assert client.base_url == "https://api.perplexity.ai"

    def test_client_initialization_with_env_var(self, mock_api_key, monkeypatch):
        """Test client initialization with API key from environment."""
        monkeypatch.setenv("PERPLEXITY_API_KEY", mock_api_key)
        client = PerplexityClient()
        assert client.api_key == mock_api_key

    def test_client_initialization_missing_api_key(self):
        """Test that client raises error when API key is missing."""
        with pytest.raises(ValueError, match="API key is required"):
            PerplexityClient()

    def test_client_initialization_custom_base_url(self, mock_api_key):
        """Test client initialization with custom base URL."""
        custom_url = "https://custom-api.example.com"
        client = PerplexityClient(api_key=mock_api_key, base_url=custom_url)
        assert client.base_url == custom_url

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_ask_simple_question(self, mock_session_class, mock_api_key, mock_response):
        """Test asking a simple question."""
        # Setup mock
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        mock_response_obj.json.return_value = mock_response
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        response = client.ask("What is Python?")

        assert response == "This is a test response."
        mock_session.post.assert_called_once()

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_ask_with_system_message(self, mock_session_class, mock_api_key, mock_response):
        """Test asking a question with system message."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        mock_response_obj.json.return_value = mock_response
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        response = client.ask(
            "What is Python?", 
            system_message="You are a helpful assistant."
        )

        assert response == "This is a test response."
        
        # Check that system message was included in the request
        call_args = mock_session.post.call_args
        request_data = call_args[1]['json']
        messages = request_data['messages']
        assert len(messages) == 2
        assert messages[0]['role'] == 'system'
        assert messages[0]['content'] == "You are a helpful assistant."

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_ask_with_different_model(self, mock_session_class, mock_api_key, mock_response):
        """Test asking a question with different model."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        mock_response_obj.json.return_value = mock_response
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        response = client.ask("What is Python?", model=PerplexityModel.SONAR_SMALL_CHAT)

        assert response == "This is a test response."
        
        # Check that correct model was used
        call_args = mock_session.post.call_args
        request_data = call_args[1]['json']
        assert request_data['model'] == PerplexityModel.SONAR_SMALL_CHAT.value

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_ask_stream(self, mock_session_class, mock_api_key, mock_stream_response):
        """Test streaming response."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        
        # Mock streaming response
        mock_lines = [
            "data: " + json.dumps(chunk) for chunk in mock_stream_response
        ] + ["data: [DONE]"]
        
        mock_response_obj.iter_lines.return_value = mock_lines
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        response_chunks = list(client.ask_stream("What is Python?"))

        expected_content = ["This ", "is ", "a test."]
        assert response_chunks == expected_content

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_search_functionality(self, mock_session_class, mock_api_key, mock_response):
        """Test search functionality."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        mock_response_obj.json.return_value = mock_response
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        response = client.search("Latest Python news")

        assert response == "This is a test response."
        
        # Should use online model for search
        call_args = mock_session.post.call_args
        request_data = call_args[1]['json']
        assert "online" in request_data['model'] or request_data['model'] == "sonar-pro"

    def test_get_available_models(self, mock_api_key):
        """Test getting available models."""
        client = PerplexityClient(api_key=mock_api_key)
        models = client.get_available_models()
        
        assert isinstance(models, list)
        assert len(models) > 0
        assert "sonar-pro" in models
        assert "llama-3.1-8b-instruct" in models

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_api_error_handling(self, mock_session_class, mock_api_key):
        """Test API error handling."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        
        # Mock HTTP error
        from requests.exceptions import HTTPError
        mock_response_obj = Mock()
        mock_response_obj.status_code = 401
        mock_response_obj.reason = "Unauthorized"
        mock_response_obj.json.return_value = {
            "error": {"message": "Invalid API key"}
        }
        
        http_error = HTTPError()
        http_error.response = mock_response_obj
        mock_session.post.side_effect = http_error

        client = PerplexityClient(api_key=mock_api_key)
        
        with pytest.raises(PerplexityAPIError) as exc_info:
            client.ask("What is Python?")
        
        assert "Invalid API key" in str(exc_info.value)
        assert exc_info.value.status_code == 401

    def test_context_manager(self, mock_api_key):
        """Test context manager functionality."""
        with PerplexityClient(api_key=mock_api_key) as client:
            assert client.api_key == mock_api_key
            assert hasattr(client, 'session')

    @patch('perplexity_api.perplexity_client.requests.Session')
    def test_chat_completion_full_request(self, mock_session_class, mock_api_key, mock_response):
        """Test full chat completion request."""
        mock_session = Mock()
        mock_session_class.return_value = mock_session
        mock_response_obj = Mock()
        mock_response_obj.json.return_value = mock_response
        mock_response_obj.raise_for_status.return_value = None
        mock_session.post.return_value = mock_response_obj

        client = PerplexityClient(api_key=mock_api_key)
        
        messages = [
            Message(role="system", content="You are a helpful assistant."),
            Message(role="user", content="What is Python?")
        ]
        
        request = ChatCompletionRequest(
            model="sonar-pro",
            messages=messages,
            temperature=0.7,
            max_tokens=100
        )
        
        response = client.chat_completion(request)
        
        assert response.choices[0].message.content == "This is a test response."
        assert response.usage.total_tokens == 30
        
        # Verify request parameters
        call_args = mock_session.post.call_args
        request_data = call_args[1]['json']
        assert request_data['temperature'] == 0.7
        assert request_data['max_tokens'] == 100


class TestConvenienceFunction:
    """Test cases for convenience functions."""

    @patch('perplexity_api.perplexity_client.PerplexityClient')
    def test_ask_perplexity_function(self, mock_client_class, mock_api_key):
        """Test the ask_perplexity convenience function."""
        from perplexity_api import ask_perplexity
        
        # Mock client instance
        mock_client = Mock()
        mock_client.ask.return_value = "Test response"
        mock_client.__enter__ = Mock(return_value=mock_client)
        mock_client.__exit__ = Mock(return_value=None)
        mock_client_class.return_value = mock_client

        response = ask_perplexity("What is Python?", api_key=mock_api_key)
        
        assert response == "Test response"
        mock_client_class.assert_called_once_with(api_key=mock_api_key)
        mock_client.ask.assert_called_once_with("What is Python?", model=PerplexityModel.SONAR_PRO)
