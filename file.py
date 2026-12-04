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

with open("student.txt", "r") as file:
    content1 = file.readline()
    content2 = file.readlines()

print(f"{content1}")
print(f"{content2}")


with open("student.txt", "r") as file:
    content = file.tell()
    print(f"{content}")
    content = file.readline()
    print(f"{content}")
    content = file.tell()
    print(f"{content}")
    content = file.seek(0)
    content = file.read()
    print(f"{content}")
