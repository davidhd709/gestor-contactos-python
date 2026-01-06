def validate_name(name):
    return isinstance(name, str) and len(name.strip()) > 0

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 7

def validate_email(email):
    return "@" in email and "." in email
