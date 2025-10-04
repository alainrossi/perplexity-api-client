"""
Perplexity API Client Package

A comprehensive Python client for the Perplexity AI API.
Supports chat completions, streaming responses, and various models.
"""

from .perplexity_client import (
    PerplexityClient,
    PerplexityModel,
    PerplexityAPIError,
    Message,
    ChatCompletionRequest,
    ChatCompletionResponse,
    Usage,
    Choice,
    ask_perplexity,
)

from .config import PerplexityConfig

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

__all__ = [
    "PerplexityClient",
    "PerplexityModel", 
    "PerplexityAPIError",
    "Message",
    "ChatCompletionRequest",
    "ChatCompletionResponse",
    "Usage",
    "Choice",
    "ask_perplexity",
    "PerplexityConfig",
]



