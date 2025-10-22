nomery = {"Prikhodko": "+38033620350010",
            "Kropyvnytskyi": "+38011467044811",
            "Romanenko": "+38053094916898",
            "Derizemlya": "+3801323021338",
            "Zhuk":"+38023043222562",
            "Kuryanov": "+3800173846270",
            "Dubovets": "+38031726476940",
            "Stroganov": "+380724515698",
            "Nikolaenko": "+3801156096502",
            "Dron": "+380514527074"}

ch1 = input("номер кого ви шукаєте?:")
trig1 = 0
for i in nomery:
    if i.lower() == ch1.lower() and nomery[i]:
        print(i, " - ", nomery[i])
        trig1 = 1
        break
if trig1 == 0:
    print("у людини ", ch1,"немає номера або її не знайдено")

ch2 = input("бажаєте знайти інформацію про людину за її номером(y/n):")

if ch2.lower() == "y":
    nomer = (input("введіть номер телефону:"))
    trig2 = 0
    for i in nomery:
        if nomer == nomery[i]:
            print("Даний номер належить", i)
            trig2 = 1
            break
    if trig2  == 0:
        print("Немає інформації про людину з номером ", nomer)
elif ch2.lower() == "n" :
    print("ok")
else:
    print("некоректний ввід")

