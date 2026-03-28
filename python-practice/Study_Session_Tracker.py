sessions = []
session = int(input("Enter session length (0 ends): "))
while session != 0:
    if session >= 15:
        sessions.append(session)
    session = int(input("Enter session length (0 ends): "))

sessions.sort()
for i in sessions:
    print(i)


    


