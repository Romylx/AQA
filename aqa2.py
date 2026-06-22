users = ["Алиса", "Боб", "Ева"]
#print(users[0])
#print(len(users))

#print("before formating", users)
#users.remove("Боб")
#users.append("Джон")
#users[0] = "Мария"
#print(users)

user_info = {
    "name": "Alisa",
    "role": "QA Engineer",
    "years": 2
}

print(user_info["name"])
print(user_info.get("role"))

user_info["role"] = "AQA"
user_info["city"] = "Moscow"
print(user_info)