# Development Standards & Guidelines

## 🎯 Purpose
This document defines the exact standards, conventions, and procedures for maintaining the M6r Portfolio codebase. Follow these rules strictly for consistency, maintainability, and quality.

---

## 📏 Code Style Standards

### Python Code (PEP 8 + Extensions)

#### 1. Naming Conventions
```python
# Classes: PascalCase
class UserAuthentication:
    pass

# Functions: snake_case
def validate_email_address():
    pass

# Constants: UPPER_SNAKE_CASE
MAX_LOGIN_ATTEMPTS = 5

# Private methods: _leading_underscore
def _internal_helper():
    pass

# Protected: Single underscore
_protected_variable = None

# Magic methods: __dunder__
def __init__(self):
    pass
```

#### 2. Type Hints (Mandatory)
```python
from typing import List, Dict, Optional, Union, Tuple

def process_data(
    items: List[Dict[str, Any]],
    user_id: int,
    options: Optional[Dict[str, str]] = None
) -> Tuple[bool, str]:
    """Process data items for user."""
    pass
```

#### 3. Docstring Format
```python
def function_name(param1: str, param2: int) -> bool:
    """
    One-line summary of function purpose.
    
    More detailed explanation if needed. Describe what the function
    does, not how it does it.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
    
    Returns:
        Description of return value
    
    Raises:
        ValueError: When input is invalid
        TypeError: When param type is wrong
    
    Example:
        >>> function_name("test", 42)
        True
    """
    pass
```

#### 4. Import Organization
```python
# Standard library imports
import os
import sys
from datetime import datetime
from typing import List, Dict

# Third-party imports
import flask
import redis
from sqlalchemy import Column

# Local application imports
from models import User
from security import validate_input
```

#### 5. Line Length & Formatting
- **Max line length**: 79 characters
- **Docstrings**: 72 characters
- **Use Black formatter** for automatic formatting
- **4 spaces** for indentation (no tabs)

#### 6. Function/Method Structure
```python
def example_function(
    long_parameter_name: str,
    another_parameter: int,
    optional_param: Optional[str] = None
) -> Dict[str, Any]:
    """Function with proper structure."""
    
    # 1. Input validation
    if not long_parameter_name:
        raise ValueError("Parameter required")
    
    # 2. Setup/initialization
    result = {}
    
    # 3. Main logic
    try:
        # Core functionality
        result['status'] = 'success'
    except Exception as e:
        # Error handling
        logger.error(f"Error: {e}")
        result['status'] = 'error'
    
    # 4. Return
    return result
```

---

## 📁 File Organization

### File Naming
- Python modules: `snake_case.py`
- Config files: `snake_case.yaml`, `snake_case.json`
- Documentation: `UPPERCASE.md`
- Tests: `test_module_name.py`

### Module Structure
```python
"""
Module docstring explaining purpose.
"""
# 1. Future imports
from __future__ import annotations

# 2. Standard library
import os
import sys

# 3. Third-party
import flask

# 4. Local
from models import User

# 5. Constants
DEFAULT_TIMEOUT = 300

# 6. Module-level variables
_cache = {}

# 7. Classes
class MyClass:
    pass

# 8. Functions
def my_function():
    pass

# 9. Main execution
if __name__ == '__main__':
    main()
```

---

## 🗂️ Directory Structure Rules

### Mandatory Folders
```
project/
├── core/           # Core business logic (NEVER mix with UI)
├── api/            # API endpoints only
├── services/       # Business services (reusable)
├── config/         # Configuration files only
├── templates/      # HTML templates only
├── static/         # Static assets only
├── tests/          # Test files only
├── docs/           # Documentation only
├── logs/           # Log files (auto-generated)
└── backups/        # Backup files (auto-generated)
```

### File Placement Rules
- **Models**: `models.py` (database) or `core/models.py`
- **Routes**: `app.py` (main) or `api/routes.py`
- **Services**: `services/[service_name].py`
- **Utils**: `utils/[utility_name].py`
- **Config**: `config/config.py`
- **Tests**: `tests/test_[module].py`

---

## 🧪 Testing Standards

### Test File Structure
```python
"""
Tests for [module_name] module.
"""
import pytest
from unittest.mock import Mock, patch

# Test classes group related tests
class TestUserAuthentication:
    """Tests for user authentication."""
    
    def setup_method(self):
        """Setup before each test."""
        self.user = User(email='test@example.com')
    
    def teardown_method(self):
        """Cleanup after each test."""
        pass
    
    def test_valid_login(self):
        """Test successful login with valid credentials."""
        result = authenticate(self.user, 'password123')
        assert result is True
    
    def test_invalid_password(self):
        """Test login failure with invalid password."""
        result = authenticate(self.user, 'wrong')
        assert result is False
```

### Test Naming
- Test files: `test_[module].py`
- Test functions: `test_[what_is_tested]`
- Test classes: `Test[ClassName]`

### Coverage Requirements
- **Minimum**: 80% overall
- **Critical modules**: 95%+ (auth, payment, security)
- **New code**: 100%

---

## 🔒 Security Standards

### 1. Input Validation
```python
from security import validate_email, sanitize_input

def process_user_input(email: str, message: str) -> bool:
    """Process user input with validation."""
    # Always validate
    if not validate_email(email):
        raise ValueError("Invalid email")
    
    # Always sanitize
    clean_message = sanitize_input(message)
    
    # Use sanitized version
    save_to_database(email, clean_message)
```

### 2. Authentication
```python
from auth import token_required, admin_required

@app.route('/api/protected')
@token_required
def protected_route(current_user):
    """Protected endpoint."""
    pass

@app.route('/api/admin')
@admin_required
def admin_route(current_user):
    """Admin-only endpoint."""
    pass
```

### 3. Secrets Management
- **NEVER** commit secrets to Git
- Use environment variables
- Use `.env` for local development
- Use secret management service in production

### 4. SQL Queries
```python
# ✅ GOOD: Use ORM
user = User.query.filter_by(email=email).first()

# ✅ GOOD: Parameterized queries
db.session.execute('SELECT * FROM users WHERE email = :email', {'email': email})

# ❌ BAD: String interpolation
db.session.execute(f'SELECT * FROM users WHERE email = {email}')
```

---

## 📝 Documentation Standards

### 1. README.md Structure
```markdown
# Project Name

Brief description (1-2 sentences)

## Features
- Feature 1
- Feature 2

## Installation
Step-by-step instructions

## Usage
Quick start examples

## Documentation
Links to detailed docs

## License
License information
```

### 2. Code Comments
```python
# Good comment: Explains WHY
# Use cache here because this query is expensive (500ms avg)
result = cache.get_or_compute('key', expensive_query)

# Bad comment: Explains WHAT (obvious from code)
# Loop through users
for user in users:
    pass
```

### 3. API Documentation
```python
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id: int):
    """
    Get user by ID.
    
    **Endpoint**: GET /api/users/:id
    
    **Authentication**: Required (JWT token)
    
    **Parameters**:
        - user_id (int): User ID
    
    **Response**:
        {
            "id": 123,
            "name": "John Doe",
            "email": "john@example.com"
        }
    
    **Status Codes**:
        - 200: Success
        - 404: User not found
        - 401: Unauthorized
    """
    pass
```

---

## 🔄 Git Standards

### Branch Naming
```
feature/add-user-authentication
fix/login-validation-bug
hotfix/critical-security-patch
refactor/improve-caching-logic
docs/update-api-documentation
```

### Commit Messages
```
type(scope): subject

body (optional)

footer (optional)
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance

**Examples**:
```
feat(auth): add JWT refresh token support

Implement refresh token rotation for better security.
Tokens expire after 7 days.

Closes #123
```

```
fix(api): resolve race condition in cache

Race condition occurred when multiple requests hit
the same uncached endpoint simultaneously.

Added mutex lock for cache writes.
```

### Pull Request Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings
```

---

## 📊 Performance Standards

### Response Time Targets
- **API endpoints**: < 200ms (p95)
- **Database queries**: < 50ms (p95)
- **Cache hit rate**: > 80%
- **Page load**: < 2s (p95)

### Code Optimization
```python
# ✅ GOOD: Use list comprehension
result = [x * 2 for x in items]

# ❌ BAD: Slow loop
result = []
for x in items:
    result.append(x * 2)

# ✅ GOOD: Use generators for large datasets
def process_large_file(filename):
    with open(filename) as f:
        for line in f:
            yield process_line(line)

# ❌ BAD: Load everything in memory
def process_large_file(filename):
    with open(filename) as f:
        lines = f.readlines()
        return [process_line(line) for line in lines]
```

---

## 🚨 Error Handling

### Standard Error Pattern
```python
import logging

logger = logging.getLogger(__name__)

def risky_operation(data: Dict) -> Optional[Result]:
    """Operation that might fail."""
    try:
        # Attempt operation
        result = process_data(data)
        return result
        
    except ValueError as e:
        # Expected errors: log and handle gracefully
        logger.warning(f"Invalid data: {e}")
        return None
        
    except Exception as e:
        # Unexpected errors: log and re-raise
        logger.error(f"Unexpected error: {e}", exc_info=True)
        raise
```

### HTTP Error Responses
```python
from flask import jsonify

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Not Found',
        'message': 'The requested resource was not found',
        'status': 404
    }), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal error: {error}", exc_info=True)
    return jsonify({
        'error': 'Internal Server Error',
        'message': 'An unexpected error occurred',
        'status': 500
    }), 500
```

---

## 📈 Logging Standards

### Log Levels
- **DEBUG**: Detailed diagnostic information
- **INFO**: Routine operations
- **WARNING**: Unexpected but handled situations
- **ERROR**: Error conditions
- **CRITICAL**: Critical failure

### Logging Pattern
```python
import logging

logger = logging.getLogger(__name__)

# DEBUG: Detailed information
logger.debug(f"Processing item {item_id} with options {options}")

# INFO: Normal operations
logger.info(f"User {user_id} logged in successfully")

# WARNING: Unexpected but handled
logger.warning(f"Cache miss for key {key}, fetching from database")

# ERROR: Error occurred
logger.error(f"Failed to send email to {email}: {error}")

# CRITICAL: System failure
logger.critical(f"Database connection lost: {error}")
```

---

## ✅ Code Review Checklist

### Before Submitting PR
- [ ] Code follows style guide
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No debug code or print statements
- [ ] No commented-out code
- [ ] No hardcoded values
- [ ] Error handling implemented
- [ ] Security implications considered
- [ ] Performance implications considered

### Reviewer Checklist
- [ ] Code is readable and maintainable
- [ ] Logic is sound
- [ ] Edge cases handled
- [ ] Tests are adequate
- [ ] Security concerns addressed
- [ ] Performance acceptable
- [ ] Documentation complete

---

## 🎯 Definition of Done

A task is complete when:
1. ✅ Code written and follows standards
2. ✅ Unit tests written and passing
3. ✅ Integration tests passing
4. ✅ Code reviewed and approved
5. ✅ Documentation updated
6. ✅ Deployed to staging
7. ✅ Manual testing completed
8. ✅ Performance validated
9. ✅ Security reviewed
10. ✅ Merged to main branch

---

## 📋 Daily Developer Workflow

```bash
# Morning routine
1. git pull origin main
2. python cli.py doctor         # Health check
3. python cli.py test           # Run tests
4. Review any failed jobs

# During development
5. Create feature branch
6. Write code + tests
7. python cli.py lint           # Check style
8. python cli.py test           # Run tests
9. Commit with proper message

# Before PR
10. python cli.py doctor        # Final health check
11. Update documentation
12. Self-review code
13. Create pull request
```

---

**Compliance**: Mandatory for all contributors
**Last Updated**: 2025-12-31
**Version**: 2.0
