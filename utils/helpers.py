"""
Helper functions for the developer tools platform.
"""

import streamlit as st
import re
from typing import Optional


def syntax_highlight(code: str, language: str = "python") -> str:
    """
    Apply syntax highlighting to code.

    Args:
        code: The code to highlight
        language: Programming language for highlighting

    Returns:
        str: Highlighted code (returns original code as Streamlit handles highlighting)
    """
    return code


def download_button(content: str, filename: str, label: str = "Download", mime_type: str = "text/plain"):
    """
    Create a download button for content.

    Args:
        content: Content to download
        filename: Name of the file to download
        label: Button label
        mime_type: MIME type of the content
    """
    st.download_button(
        label=label,
        data=content,
        file_name=filename,
        mime=mime_type,
        key=f"download_{filename}_{hash(content)}"
    )


def validate_email(email: str) -> bool:
    """
    Validate email address format.

    Args:
        email: Email address to validate

    Returns:
        bool: True if valid email format
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_url(url: str) -> bool:
    """
    Validate URL format.

    Args:
        url: URL to validate

    Returns:
        bool: True if valid URL format
    """
    pattern = r'^https?:\/\/(?:[-\w.])+(?:\:[0-9]+)?(?:\/(?:[\w\/_.])*(?:\?(?:[\w&=%.])*)?(?:\#(?:[\w.])*)?)?$'
    return re.match(pattern, url) is not None


def format_code(code: str, language: str = "python") -> str:
    """
    Format code for display.

    Args:
        code: Code to format
        language: Programming language

    Returns:
        str: Formatted code
    """
    # Basic formatting - remove extra whitespace and normalize line endings
    lines = code.split('\n')
    formatted_lines = []

    for line in lines:
        # Remove trailing whitespace but preserve indentation
        formatted_line = line.rstrip()
        formatted_lines.append(formatted_line)

    return '\n'.join(formatted_lines)


def get_file_extension(language: str) -> str:
    """
    Get file extension for a programming language.

    Args:
        language: Programming language name

    Returns:
        str: File extension
    """
    extensions = {
        "python": "py",
        "javascript": "js",
        "typescript": "ts",
        "java": "java",
        "c++": "cpp",
        "c": "c",
        "html": "html",
        "css": "css",
        "sql": "sql",
        "json": "json",
        "yaml": "yaml",
        "xml": "xml",
        "markdown": "md",
        "shell": "sh",
        "bash": "sh",
        "php": "php",
        "ruby": "rb",
        "go": "go",
        "rust": "rs",
        "swift": "swift",
        "kotlin": "kt",
        "scala": "scala",
        "r": "r",
        "matlab": "m"
    }

    return extensions.get(language.lower(), "txt")


def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to specified length.

    Args:
        text: Text to truncate
        max_length: Maximum length

    Returns:
        str: Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def count_lines(text: str) -> int:
    """
    Count number of lines in text.

    Args:
        text: Text to count lines

    Returns:
        int: Number of lines
    """
    return len(text.split('\n'))


def count_words(text: str) -> int:
    """
    Count number of words in text.

    Args:
        text: Text to count words

    Returns:
        int: Number of words
    """
    return len(text.split())


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename by removing invalid characters.

    Args:
        filename: Original filename

    Returns:
        str: Sanitized filename
    """
    # Remove invalid characters for filenames
    invalid_chars = r'[<>:"/\\|?*]'
    sanitized = re.sub(invalid_chars, '_', filename)

    # Remove multiple consecutive underscores
    sanitized = re.sub(r'_+', '_', sanitized)

    # Remove leading/trailing underscores and dots
    sanitized = sanitized.strip('_.')

    return sanitized or "unnamed_file"


def display_success_message(message: str):
    """Display a success message."""
    st.success(message)


def display_error_message(message: str):
    """Display an error message."""
    st.error(message)


def display_warning_message(message: str):
    """Display a warning message."""
    st.warning(message)


def display_info_message(message: str):
    """Display an info message."""
    st.info(message)