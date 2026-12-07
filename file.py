# file = open("student.txt","w")
# file.write("Hi my name is Ayush")
# file.close()

# file = open("student.txt", "r")
# content = file.read()

# print(f"{content}")

# file.close()

# file = open("student.txt", "a")
# content = file.write("\nI am a Full stack developer")

# file.close()

# with open("student.txt", "r") as file:
#     content1 = file.readline()
#     content2 = file.readlines()

# print(f"{content1}")
# print(f"{content2}")


# with open("student.txt", "r") as file:
#     content = file.tell()
#     print(f"{content}")
#     content = file.readline()
#     print(f"{content}")
#     content = file.tell()
#     print(f"{content}")
#     content = file.seek(0)
#     content = file.read()
#     print(f"{content}")


import json

employee = { "name": "Ayush",
             "age": 24,
            "department": "IT",
            "skills": ["Python", "JavaScript", "HTML", "CSS"]}

# object = json.dumps(employee, indent = 4)
# print(f"{object}")

# {
#     "name": "Ayush",
#     "age": 24,
#     "department": "IT",
#     "skills": [
#         "Python",
#         "JavaScript",
#         "HTML",
#         "CSS"
#     ]
# }
# employee = '{ "name": "Ayush", "age": 24, "department": "IT","skills": ["Python", "JavaScript", "HTML", "CSS"]}'
# object = json.loads(employee)
# print(f"{object}")
# print(object["name"])


with open("student.json","w") as file:
    json.dump(employee,file,indent=4)

with open("student.json","r") as file:
    data = json.load(file)

print(data)
print(data["name"])
print(data["skills"])