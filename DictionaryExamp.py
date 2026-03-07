# dictionary kullanıp masa, masada oturan öğrenci bilgileri tutan bir
#  dictionary kullanacağız.
# Kalsın şuan bu.
Classroom = {
    "Table1": {
        "Student1": {
            "Name": "Ertuğ",
            "Age": 20,
            "City": "Ist"
        },
        "Student2": {
            "Name": "Ali",
            "Age": 24,
            "City": "Baghdad"
        }
    },
    "Table2": {
        "Student1": {
            "Name": "İrem",
            "Age": 21,
            "City": "Kırklareli"
        },
        "Student2": {
            "Name": "Taha",
            "Age": 20,
            "City": "Kırklareli"
        },
        "Student3": {
            "Name": "Cihan",
            "Age": 19,
            "City": "Istanbul"
        }
    },
    "Table3": {
        "Student1": {
            "Name": "Amjad",
            "Age": 20,
            "City": "USA"
        },
        "Student2": {
            "Name": "Omar",
            "Age": 20,
            "City": "Lebanon"
        }
    },
    "Table4": {
        "Student1": {
            "Name": "Arda",
            "Age": 21,
            "City": "Bursa"
        },
        "Student2": {
            "Name": "Ali Yasir",
            "Age": 20,
            "City": "Gümüşhane"
        },
        "Student3": {
            "Name": "Selahaddin",
            "Age": 20,
            "City": "Trabzon"
        },
        "Student4": {
            "Name": "Yiğit Taha",
            "Age": 20,
            "City": "İstanbul"
        }
    },
    "Table5": {
        "Student1": {
            "Name": "Fatma Zehra",
            "Age": 21,
            "City": "Trakya"
        },
        "Student2": {
            "Name": "Emirhan",
            "Age": 20,
            "City": "Kırklareli"
        },
        "Student3": {
            "Name": "Kübra",
            "Age": 19,
            "City": "Iğdır"
        }
    }
}

# For Dictionary
for table, students in Classroom.items():
    print(f"\n{table}")
    for student, info in students.items():
        print(f"Name: {info['Name']}, Age: {info['Age']}, City: {info['City']}")

ClassroomArr = [
    [
        {"Name": "Ertuğ", "Age": 20, "City": "Ist"},
        {"Name": "Ali", "Age": 24, "City": "Baghdad"}
    ],
    [
        {"Name": "İrem", "Age": 21, "City": "Kırklareli"},
        {"Name": "Taha", "Age": 20, "City": "Kırklareli"},
        {"Name": "Cihan", "Age": 19, "City": "Istanbul"}
    ],
    [
        {"Name": "Amjad", "Age": 20, "City": "USA"},
        {"Name": "Omar", "Age": 20, "City": "Lebanon"}
    ],
    [
        {"Name": "Arda", "Age": 21, "City": "Bursa"},
        {"Name": "Ali Yasir", "Age": 20, "City": "Gümüşhane"},
        {"Name": "Selahaddin", "Age": 20, "City": "Trabzon"},
        {"Name": "Yiğit Taha", "Age": 20, "City": "İstanbul"}
    ],
    [
        {"Name": "Fatma Zehra", "Age": 21, "City": "Trakya"},
        {"Name": "Emirhan", "Age": 20, "City": "Kırklareli"},
        {"Name": "Kübra", "Age": 19, "City": "Iğdır"}
    ]
]

# For Array Use
for i, table in enumerate(ClassroomArr, 1):
    print(f"\nTable {i}")
    for student in table:
        print(f"Name: {student['Name']}, Age: {student['Age']}, City: {student['City']}")
