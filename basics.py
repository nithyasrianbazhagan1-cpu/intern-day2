'''intern= {
    "name": "Nithyasri",
    "Age":19,
    "domain":"AI",
    "year of studying":3
}
print(intern)
print(intern["name"])
print(intern["domain"])
print(intern.get("name"))
print(intern.get("year of studying"))
print(intern.get("cgpa","not found"))
for key in intern:
    print(key,":",intern.get(key))
intern.update({
    "cgpa":8.9,
    "contact":9876543210
})
intern["domain"]="Data Science"
intern.update({
    "company":"ABC",
    "skills":["Python","ML","AI"]})
for key,value in intern.items():
   print(key,":",value)

   
intern_details=("Nithyasri","IT","AI",3)
print(intern_details)
print(intern_details.index("AI"))
print(intern_details.index("IT"))
name,department,domain,year=intern_details
print(name)
print(department)
print(domain)
print(year)

skills={"Python","ML","AI"}
print(skills)
skills.add("Data Science")
skills.add("java")
print(skills)
skills.remove("java")
print(skills)
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a.union(b))
print(a.intersection(b))
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

print(a.difference(b))
print(a.symmetric_difference(b))

def student_details(name="user",department="aamec"):
    print("Name:",name)
    print("Department:",department)
student_details("Nithyasri","IT")
student_details()'''

numbers = [1, 2, 3, 4, 5]
x={n:n*n*n for n in numbers}
print(x)

marks = [45, 80, 35, 90, 60]

print(sum(marks))
print(max(marks))
print(min(marks))
print(len(marks))