names = ["Arun","Bala","Charan","Divya","Esha"]
marks = [85,72,38,105,91]
valid_students = 0

for index,(name,mark) in enumerate(zip(names,marks),start=1):
    if mark<0 or mark>100:
        print(f"Invalid marks for {name} - Skipped")
        continue
    elif mark<=100 and mark >= 80:
        print(f"{index}. {name} - {mark} - Excellent")
        valid_students +=1
    elif mark<=79 and mark>=60:
        print(f"{index}. {name} - {mark} - Good")
        valid_students +=1
    elif mark<=59 and mark>=40:
        print(f"{index}. {name} - {mark} - Average")
        valid_students +=1
    elif mark<40 and mark>=0:
        print(f"{index}. {name} - {mark} - Fail")
        valid_students +=1
    
print(f"\nTotal Valid Students: {valid_students}" )
    
    
