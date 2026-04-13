"""10. Գրել Python ֆունկցիա,
որը ստանում է dictionary, վերադարձնում է նոր dictionary,
որտեղ արժեքները սորտավորված են թվային աճման կարգով։"""

def sortavorum(my_dict):
    return dict(sorted(my_dict.items(), key=lambda x: x[1]))

        
new_dict = {
    "hello":6,
    "python":5,  
    "XX":100}

print(sortavorum(new_dict))