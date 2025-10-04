# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2024-10-04

### Added
- Initial release of Perplexity API Client
- Support for all Perplexity AI models (Sonar, Llama, Mixtral, CodeLlama)
- Comprehensive Python client with type hints
- Streaming response support
- Context manager support for automatic resource cleanup
- Error handling with custom exception classes
- Configuration management via environment variables
- Multiple usage patterns: simple ask(), streaming, and full chat completion
- Search functionality using online models
- Convenience functions for quick usage
- Comprehensive documentation and examples
- GitHub Actions CI/CD pipeline
- Code quality tools integration (Black, Flake8, MyPy, Bandit)
- PyPI publishing workflow
- MIT License

### Features
- **PerplexityClient**: Main client class with full API support
- **Streaming Support**: Real-time response streaming
- **Multiple Models**: Support for all available Perplexity models
- **Type Safety**: Full type hints and structured data classes
- **Error Handling**: Comprehensive error handling with PerplexityAPIError
- **Configuration**: Environment-based configuration with PerplexityConfig
- **Context Management**: Built-in support for Python context managers
- **Search**: Dedicated search functionality for online models
- **Examples**: Comprehensive example script demonstrating all features

### Documentation
- Detailed README with installation and usage instructions
- API reference documentation
- Contributing guidelines
- Code examples for all major features
- Development setup instructions

### Development
- Modern Python packaging with pyproject.toml
- GitHub Actions workflows for CI/CD
- Code quality enforcement
- Security scanning with Bandit
- Test coverage reporting
- Automated PyPI publishing on releases

[Unreleased]: https://github.com/yourusername/perplexity-api-client/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/perplexity-api-client/releases/tag/v1.0.0
