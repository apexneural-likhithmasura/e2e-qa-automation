"""Authentication test fixtures and test data."""

from pydantic import BaseModel, EmailStr, field_validator


class TestUser(BaseModel):
    """Test user model for authentication tests."""

    email: EmailStr
    password: str
    name: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        """
        Validate password meets minimum requirements.

        Args:
            v: Password string.

        Returns:
            Validated password.

        Raises:
            ValueError: If password doesn't meet requirements.
        """
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v


class LoginCredentials(BaseModel):
    """Login credentials model."""

    email: str
    password: str
    remember_me: bool = False


# Test user data fixtures
VALID_TEST_USER = TestUser(
    email="test@example.com",
    password="TestPassword123!",
    name="Test User",
)

INVALID_TEST_USER = TestUser(
    email="invalid@example.com",
    password="WrongPassword123!",
    name="Invalid User",
)

NON_EXISTENT_USER = TestUser(
    email="nonexistent@example.com",
    password="SomePassword123!",
    name="Non-existent User",
)

# Edge case test data
EMPTY_EMAIL = ""
EMPTY_PASSWORD = ""
INVALID_EMAIL_FORMAT = "not-an-email"
SHORT_PASSWORD = "short"
LONG_PASSWORD = "A" * 100  # Very long password
SPECIAL_CHARS_PASSWORD = "!@#$%^&*()_+-=[]{}|;:,.<>?"


def get_test_user(user_type: str = "valid") -> TestUser:
    """
    Get test user by type.

    Args:
        user_type: Type of test user ("valid", "invalid", "non_existent").

    Returns:
        TestUser instance.

    Raises:
        ValueError: If user_type is not recognized.
    """
    user_map = {
        "valid": VALID_TEST_USER,
        "invalid": INVALID_TEST_USER,
        "non_existent": NON_EXISTENT_USER,
    }
    if user_type not in user_map:
        raise ValueError(f"Unknown user type: {user_type}. Use: {', '.join(user_map.keys())}")
    return user_map[user_type]


def create_test_credentials(
    email: str,
    password: str,
    remember_me: bool = False,
) -> LoginCredentials:
    """
    Create login credentials.

    Args:
        email: Email address.
        password: Password.
        remember_me: Whether to remember user.

    Returns:
        LoginCredentials instance.
    """
    return LoginCredentials(
        email=email,
        password=password,
        remember_me=remember_me,
    )

