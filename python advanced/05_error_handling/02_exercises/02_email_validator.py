class NameTooShortError(Exception):
    def __init__(self, message):
        self.message = message

class MustContainAtSymbolError(Exception):
    def __init__(self,message):
        self.message = message

class InvalidDomainError(Exception):
    def __init__(self, message):
        self.message = message

token = input()
DOMAINS = [
    '.com',
    '.bg',
    '.org',
    '.net'
]

while token != "End":

    email = token
    name =  email.split("@")[0]
    domain = '.' + email.split(".")[-1]


    if len(name) <= 4:
        raise NameTooShortError("Name must be more than 4 characters")

    if '@' not in email:
        raise MustContainAtSymbolError("Email must contain @")

    if domain not in DOMAINS:
        raise InvalidDomainError(f"Domain must be one of the following: .com, .bg, .org, .net")

    print("Email is valid")



    token = input()