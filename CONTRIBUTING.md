# Contributing to RAG Project

Thank you for your interest in contributing to this RAG Workshop project! This document provides guidelines for contributing.

## 🎯 Ways to Contribute

- **Bug Reports**: Found a bug? Open an issue with details
- **Feature Requests**: Have an idea? Share it in an issue
- **Documentation**: Improve READMEs, comments, or examples
- **Code**: Fix bugs or add new features
- **Examples**: Add new demo scripts or use cases

## 🚀 Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/rag-project.git
   cd rag-project
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🔧 Development Workflow

1. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**:
   - Write clear, commented code
   - Follow Python PEP 8 style guidelines
   - Add docstrings to functions and classes
   - Test your changes

3. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add: brief description of changes"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open a Pull Request**:
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Describe your changes clearly

## 📝 Code Style Guidelines

- Follow [PEP 8](https://pep8.org/) style guide
- Use meaningful variable and function names
- Add comments for complex logic
- Include docstrings for functions and classes
- Keep functions focused and concise

### Example Function Style

```python
def chunk_document(text: str, chunk_size: int = 200) -> List[str]:
    """
    Split a document into smaller chunks.
    
    Args:
        text: The document text to split
        chunk_size: Maximum size of each chunk in characters
        
    Returns:
        List of text chunks
    """
    # Implementation here
    pass
```

## 🧪 Testing

- Test your changes with the sample documents
- Run existing demo scripts to ensure nothing breaks
- Add new test scripts if you're adding new features
- Document any new dependencies in `requirements.txt`

## 📋 Pull Request Guidelines

### Good PR Description

- Clear title summarizing the change
- Description of what was changed and why
- Reference any related issues (#123)
- Screenshots for UI changes (if applicable)

### Example PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing
How did you test these changes?

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review of code completed
- [ ] Comments added for complex code
- [ ] Documentation updated if needed
- [ ] No new warnings generated
```

## 🐛 Reporting Bugs

When reporting bugs, include:

1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: How to trigger the bug
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: 
   - Python version
   - OS (Windows, Mac, Linux)
   - Relevant package versions
6. **Error Messages**: Full error traceback if applicable

### Bug Report Template

```markdown
**Description**
A clear description of the bug

**To Reproduce**
Steps to reproduce:
1. Run script X
2. With input Y
3. See error

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Environment**
- Python: 3.10
- OS: Ubuntu 22.04
- Package versions: (paste relevant versions)

**Error Message**
```
Paste full error traceback here
```
```

## 💡 Feature Requests

When suggesting features:

1. **Use Case**: Explain the problem you're trying to solve
2. **Proposed Solution**: Your idea for solving it
3. **Alternatives**: Other solutions you've considered
4. **Examples**: Code examples or mockups if applicable

## 📚 Adding New Demos

If you're adding a new demo script:

1. Follow the naming convention: `feature_demo.py`
2. Add a clear docstring at the top explaining what it demonstrates
3. Include comments throughout the code
4. Update the README.md with information about your demo
5. Add sample output or screenshots if helpful

## 🤔 Questions?

If you have questions about contributing:

- Open an issue with the "question" label
- Check existing issues and discussions
- Review the README.md for project overview

## 📜 Code of Conduct

### Our Standards

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Accept criticism gracefully

### Unacceptable Behavior

- Harassment or discriminatory language
- Trolling or personal attacks
- Publishing others' private information
- Other unprofessional conduct

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!

---

**Happy Contributing!** 🚀
