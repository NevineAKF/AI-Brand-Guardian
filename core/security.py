"""
Security utilities for input sanitization and validation.
"""

import re
from typing import Optional
from bleach import clean
import html


class SecurityValidator:
    """Validates and sanitizes user inputs."""
    
    # Dangerous patterns that might indicate injection attempts
    INJECTION_PATTERNS = [
        r'ignore\s+(all\s+)?previous\s+instructions',
        r'disregard\s+(all\s+)?above',
        r'forget\s+everything',
        r'new\s+instructions?:',
        r'system\s*:',
        r'<\s*script',
        r'javascript\s*:',
        r'ignore\s+.*instructions',
        r'\.\./\.\./',  # Path traversal
        r'[\x00-\x08\x0B\x0C\x0E-\x1F]',  # Control characters
    ]
    
    @staticmethod
    def sanitize_brand_name(brand_name: str) -> str:
        """
        Sanitize brand name input.
        
        Args:
            brand_name: Raw brand name from user
            
        Returns:
            Sanitized brand name
            
        Raises:
            ValueError: If input contains dangerous patterns
        """
        if not brand_name:
            raise ValueError("Brand name cannot be empty")
        
        # Remove HTML tags
        brand_name = clean(brand_name, tags=[], strip=True)
        
        # Decode HTML entities
        brand_name = html.unescape(brand_name)
        
        # Check for injection patterns
        for pattern in SecurityValidator.INJECTION_PATTERNS:
            if re.search(pattern, brand_name, re.IGNORECASE):
                raise ValueError(
                    f"Input contains suspicious pattern: {pattern}"
                )
        
        # Limit length
        if len(brand_name) > 100:
            raise ValueError("Brand name too long (max 100 characters)")
        
        # Allow only alphanumeric, spaces, hyphens, and underscores
        if not re.match(r'^[a-zA-Z0-9\s\-_]+$', brand_name):
            raise ValueError(
                "Brand name contains invalid characters. "
                "Only letters, numbers, spaces, hyphens, and underscores allowed."
            )
        
        return brand_name.strip()
    
    @staticmethod
    def sanitize_signal_text(text: str, max_length: int = 1000) -> str:
        """
        Sanitize signal text from external sources.
        
        Args:
            text: Raw text from web/API
            max_length: Maximum allowed length
            
        Returns:
            Sanitized text
        """
        if not text:
            return ""
        
        # Remove HTML tags
        text = clean(text, tags=[], strip=True)
        
        # Decode HTML entities
        text = html.unescape(text)
        
        # Remove control characters
        text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F]', '', text)
        
        # Truncate
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        return text.strip()
    
    @staticmethod
    def validate_sql_query(query: str) -> bool:
        """
        Validate SQL query for dangerous operations.
        
        Args:
            query: SQL query string
            
        Returns:
            True if safe, False otherwise
        """
        query_lower = query.lower()
        
        # Disallow dangerous operations
        dangerous_keywords = [
            'drop', 'delete', 'truncate', 'alter', 
            'create', 'insert', 'update', 'grant',
            'exec', 'execute', '--', ';--'
        ]
        
        for keyword in dangerous_keywords:
            if keyword in query_lower:
                return False
        
        return True


def sanitize_for_llm_prompt(text: str) -> str:
    """
    Prepare text for safe inclusion in LLM prompts.
    
    Args:
        text: User-provided or external text
        
    Returns:
        Sanitized text safe for LLM prompts
    """
    # Use SecurityValidator
    text = SecurityValidator.sanitize_signal_text(text)
    
    # Escape special characters that might break prompt structure
    # Replace newlines with spaces to prevent prompt injection via newlines
    text = text.replace('\n', ' ')
    text = text.replace('\r', ' ')
    
    # Escape curly braces (used in f-strings)
    text = text.replace('{', '{{').replace('}', '}}')
    
    return text
