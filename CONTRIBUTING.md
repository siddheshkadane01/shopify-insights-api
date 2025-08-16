# Contributing to Shopify Store Insights-Fetcher

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🚀 Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/shopify-insights-fetcher.git`
3. Create a virtual environment: `python -m venv .venv`
4. Activate it: `source .venv/bin/activate` (or `.venv\Scripts\activate` on Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Run tests: `python test_submission.py`

## 🔄 Development Workflow

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Add tests for new functionality
4. Ensure all tests pass: `python test_submission.py`
5. Commit with clear messages: `git commit -m "Add: new feature description"`
6. Push to your fork: `git push origin feature/your-feature-name`
7. Create a Pull Request

## 📝 Code Guidelines

### Python Code Style
- Follow PEP 8 guidelines
- Use type hints for all function parameters and return values
- Add docstrings to all classes and functions
- Keep functions focused and under 50 lines when possible

### API Guidelines
- Follow RESTful conventions
- Use appropriate HTTP status codes
- Include comprehensive error handling
- Document all endpoints with examples

### Testing
- Add tests for new features
- Maintain existing test coverage
- Test both success and error scenarios

## 🐛 Bug Reports

When reporting bugs, please include:
- Python version
- FastAPI version
- Steps to reproduce
- Expected vs actual behavior
- Error messages and stack traces
- Sample URLs that cause the issue

## 💡 Feature Requests

For new features, please:
- Check existing issues first
- Describe the use case
- Explain how it would benefit users
- Consider implementation complexity

## 🔒 Security

For security vulnerabilities, please:
- Do NOT open a public issue
- Email the maintainers directly
- Provide detailed reproduction steps
- Allow time for fixes before disclosure

## 📋 Pull Request Checklist

Before submitting a PR, ensure:
- [ ] Code follows style guidelines
- [ ] Tests are added and passing
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] No breaking changes (or clearly documented)
- [ ] Performance impact is considered

## 🏆 Recognition

Contributors will be:
- Listed in the README.md file
- Mentioned in release notes
- Given appropriate credit

Thank you for contributing! 🎉
