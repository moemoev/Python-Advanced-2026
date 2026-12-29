class PasswordToShort(Exception):
    def __init__(self, message):
        self.message = message

class PasswordToCommonError(Exception):
    def __init__(self, message):
        self.message = message

class PasswordNoSpecialCharacterError(Exception):
    def __init__(self, message):
        self.message = message

class PasswordContainsSpacesError(Exception):
    def __init__(self, message):
        self.message = message