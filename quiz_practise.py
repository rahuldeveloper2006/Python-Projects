quiz_questions = [
    [
        "1. What is Python?",
        "Programming Language",
        "Database",
        "Operating System",
        "Web Browser",
        "a"
    ],
    [
        "2. Who developed Python?",
        "James Gosling",
        "Guido van Rossum",
        "Dennis Ritchie",
        "Bjarne Stroustrup",
        "b"
    ],
    [
        "3. Which keyword is used to define a function?",
        "function",
        "define",
        "def",
        "fun",
        "c"
    ],
    [
        "4. Which data type stores key-value pairs?",
        "List",
        "Tuple",
        "Set",
        "Dictionary",
        "d"
    ],
    [
        "5. Which symbol is used for comments in Python?",
        "//",
        "#",
        "/* */",
        "--",
        "b"
    ],
    [
        "6. What is the output of print(2 ** 3)?",
        "6",
        "8",
        "9",
        "5",
        "b"
    ],
    [
        "7. Which collection is immutable?",
        "List",
        "Dictionary",
        "Tuple",
        "Set",
        "c"
    ],
    [
        "8. Which function returns the length of a list?",
        "size()",
        "count()",
        "length()",
        "len()",
        "d"
    ],
    [
        "9. What is the index of the first element in a list?",
        "0",
        "1",
        "-1",
        "None",
        "a"
    ],
    [
        "10. Which method adds an element at the end of a list?",
        "insert()",
        "append()",
        "add()",
        "extend_one()",
        "b"
    ],
    [
        "11. Which loop is used to iterate over a sequence?",
        "repeat",
        "foreach",
        "for",
        "iterate",
        "c"
    ],
    [
        "12. What is the output of print(10 // 3)?",
        "3.33",
        "3",
        "1",
        "4",
        "b"
    ],
    [
        "13. Which operator checks equality?",
        "=",
        "!=",
        "==",
        ">=",
        "c"
    ],
    [
        "14. Which keyword is used for inheritance in Python?",
        "extends",
        "inherits",
        "super",
        "No special inheritance keyword",
        "d"
    ],
    [
        "15. What does self represent in a class?",
        "Current object instance",
        "Parent class",
        "Class name",
        "Constructor",
        "a"
    ],
    [
        "16. Which method is called automatically when an object is created?",
        "__start__()",
        "__init__()",
        "__main__()",
        "__create__()",
        "b"
    ],
    [
        "17. Which data structure does not allow duplicate elements?",
        "List",
        "Tuple",
        "Set",
        "String",
        "c"
    ],
    [
        "18. Which keyword handles exceptions?",
        "catch",
        "error",
        "finally",
        "except",
        "d"
    ],
    [
        "19. What is the output of print(len([10, 20, 30]))?",
        "2",
        "3",
        "10",
        "30",
        "b"
    ],
    [
        "20. Which function converts a string into an integer?",
        "str()",
        "float()",
        "int()",
        "bool()",
        "c"
    ]
]
print("\n\nWelcome to Our Quiz Application!")
your_balance = 0
i = 1
prize_per_questions = 10000
for question in quiz_questions:
    print(f"\n\n{question[0]}")
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")
    ans = input("Choose the correct option : ").lower()

    #now check the ans
    if(ans == question[5]):
        print(f"Correct ans! You win {prize_per_questions} Rupees")
        your_balance += prize_per_questions
        print(f"Now Your total winnings are : {your_balance}")
        i+=1
    else:
        print("Incorrect answer! ")
        print(f"Correct answer is {question[5]}")
        print("Better luck next time! ..... By")
        break

    want = int(input("\nDo you want to attempt next question ? Enter 1 for Yes 0 for NO : "))
    if want == 0:
        print("Thank you for participating!")
        print(f"your Total Winning prizes are : {your_balance}")
        break
    if(i == len(quiz_questions)):
        print(f"Wow! outstanding performance\nyou attempt all questions with correct answers\nyou win total{your_balance} rupees\nthankyou")



