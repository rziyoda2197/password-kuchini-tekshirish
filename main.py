import re

def parol_kuchi(parol):
    shartlar = [
        len(parol) >= 8,  # kamida 8 ta belgi
        re.search(r"[A-Z]", parol),  # katta harf
        re.search(r"[a-z]", parol),  # kichik harf
        re.search(r"\d", parol),  # raqam
        re.search(r"[!@#$%^&*()_+=-{};:'<>,./?]", parol)  # maxsus belgi
    ]

    return all(shartlar)

# Test qilish
print(parol_kuchi("Parol123!"))  # True
print(parol_kuchi("parol123"))  # False
print(parol_kuchi("PAROL123!"))  # False
print(parol_kuchi("Parol123"))  # False
print(parol_kuchi("Parol123!@#"))  # False
