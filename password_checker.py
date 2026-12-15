"""Password strength evaluation logic."""

import math
import re


COMMON_PASSWORDS = {
    "123456",
    "123456789",
    "qwerty",
    "password",
    "password1",
    "111111",
    "abc123",
    "letmein",
    "admin",
}


def check_strength(password):
    """Return a strength label and a list of security suggestions."""
    if not password:
        return "Not set", ["Enter a password to check."]

    score = 0
    character_sets = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[a-z]", password):
        character_sets += 1
    else:
        suggestions.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        character_sets += 1
    else:
        suggestions.append("Add uppercase letters.")

    if re.search(r"\d", password):
        character_sets += 1
    else:
        suggestions.append("Add at least one number.")

    if re.search(r"[^\w\s]", password):
        character_sets += 1
    else:
        suggestions.append("Add a special character.")

    score += character_sets

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use 12 or more characters for stronger protection.")

    if len(password) >= 16:
        score += 1

    if len(password) < 8:
        score = min(score, 2)

    if password.lower() in COMMON_PASSWORDS:
        score = 1
        suggestions = ["Avoid common passwords."]

    if re.search(r"(.)\1{2,}", password):
        score = max(1, score - 1)
        suggestions.append("Avoid repeated characters.")

    if score <= 2:
        return "Weak", deduplicate(suggestions)
    if score <= 4:
        return "Moderate", deduplicate(suggestions)
    if score <= 6:
        return "Strong", deduplicate(suggestions)
    return "Very Strong", ["Excellent password strength."]


def estimated_entropy(password):
    """Estimate password entropy based on the character sets used."""
    if not password:
        return 0.0

    pool_size = 0
    if re.search(r"[a-z]", password):
        pool_size += 26
    if re.search(r"[A-Z]", password):
        pool_size += 26
    if re.search(r"\d", password):
        pool_size += 10
    if re.search(r"[^\w\s]", password):
        pool_size += 32
    if re.search(r"\s", password):
        pool_size += 1

    if pool_size == 0:
        pool_size = 26
    return len(password) * math.log2(pool_size)


def deduplicate(items):
    """Remove duplicate suggestions while preserving order."""
    return list(dict.fromkeys(items))
