

print("\n" + "="*50)
print("            STUDENT INFO")
print("="*50)

students = [
    {"id": "STD001", "name": "Ali", "father": "Ahmed", "cnic": "12345-1234567-1", "city": "Karachi", "caste": "Sheikh", "status": "Unmarried"},
    {"id": "STD002", "name": "Bilal", "father": "Khan", "cnic": "22345-1234567-2", "city": "Karachi", "caste": "Pathan", "status": "Unmarried"},
    {"id": "STD003", "name": "Usman", "father": "Raza", "cnic": "32345-1234567-3", "city": "Karachi", "caste": "Syed", "status": "Unmarried"},
    {"id": "STD004", "name": "Hamza", "father": "Iqbal", "cnic": "42345-1234567-4", "city": "Karachi", "caste": "Rajput", "status": "Unmarried"},
    {"id": "STD005", "name": "Zain", "father": "Farooq", "cnic": "52345-1234567-5", "city": "Karachi", "caste": "Mughal", "status": "Unmarried"},
    {"id": "STD006", "name": "Saad", "father": "Javed", "cnic": "62345-1234567-6", "city": "Karachi", "caste": "Malik", "status": "Unmarried"},
    {"id": "STD007", "name": "Hassan", "father": "Nadeem", "cnic": "72345-1234567-7", "city": "Karachi", "caste": "Qureshi", "status": "Unmarried"},
    {"id": "STD008", "name": "Taha", "father": "Saeed", "cnic": "82345-1234567-8", "city": "Karachi", "caste": "Ansari", "status": "Unmarried"},
    {"id": "STD009", "name": "Ayaan", "father": "Salman", "cnic": "92345-1234567-9", "city": "Karachi", "caste": "Shaikh", "status": "Unmarried"},
    {"id": "STD010", "name": "Daniyal", "father": "Yousuf", "cnic": "10345-1234567-0", "city": "Karachi", "caste": "Butt", "status": "Unmarried"}
]

for student in students:
    print("\n" + "-"*50)
    print(f"Student ID       : {student['id']}")
    print(f"Name             : {student['name']}")
    print(f"Father Name      : {student['father']}")
    print(f"CNIC             : {student['cnic']}")
    print(f"City             : {student['city']}")
    print(f"Caste            : {student['caste']}")
    print(f"Marital Status   : {student['status']}")
    print("-"*50)

print("\n" + "="*50)
print("        END OF STUDENT RECORD")
print("="*50)