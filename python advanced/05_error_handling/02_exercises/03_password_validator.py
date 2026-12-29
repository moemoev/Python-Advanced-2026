from passwaord_validator_exceptions import PasswordToShort, PasswordToCommonError, PasswordNoSpecialCharacterError, PasswordContainsSpacesError

def password_is_common(pw: str):
    length = len(pw)

    count_digits = sum(ch.isdigit() for ch in pw)
    count_letters = sum(ch.isalpha() for ch in pw)
    count_special = sum(ch in SPECIAL_CHARACTERS for ch in password)

    return [count_digits == length, count_letters==length, count_special == length]

token = input()
SPECIAL_CHARACTERS = [
    "@",
    "*",
    "&",
    "%"
]

while token != "Done":
    password = token

    if len(password) < 8:
        raise PasswordToShort("Password must contain at least 8 characters")

    if any(password_is_common(password)):
        raise PasswordToCommonError("Password must be a combination of digits, letters, and special characters")

    if all(ch not in password for ch in SPECIAL_CHARACTERS):
        raise PasswordNoSpecialCharacterError("Password must contain at least 1 special character")

    if password != password.replace(" ", ""):
        raise PasswordContainsSpacesError("Password must not contain empty spaces")

    print("Password is valid")

    token = input()