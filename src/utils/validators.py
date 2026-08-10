def is_valid_email(email: str) -> bool:
    import re
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None
