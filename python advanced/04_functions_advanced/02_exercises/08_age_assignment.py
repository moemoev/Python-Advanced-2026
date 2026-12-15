def age_assignment(*args, **kwargs):
    result = {}
    for first_chr, age in kwargs.items():
        for name in args:
            if name.startswith(first_chr):
                result[name] = age

    return "\n".join(f"{name} is {age} years old." for name, age in sorted(result.items(), key=lambda x: x[0]))

print(age_assignment("Peter", "George", G=26, P=19))
print(age_assignment("Amy", "Bill", "Willy", W=36, A=22, B=61))
