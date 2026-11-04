marks = [35, 60, 45, 80, 35, 55, 60, 95, 40, 80]

valid_marks = [mark for mark in marks if mark >= 40]
processed = sorted(set(valid_marks))
qualified = [mark for mark in processed if mark >= 60]
top_three = qualified[-3:]

print("Processed marks:", processed)
print("Qualified marks:", qualified)
print("Top three:", top_three)
