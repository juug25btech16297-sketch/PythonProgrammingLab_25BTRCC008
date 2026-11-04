def evaluate(m1, m2, m3, attendance):
    average = (m1 + m2 + m3) / 3
    marks_ok = m1 >= 40 and m2 >= 40 and m3 >= 40
    average_ok = average >= 75
    attendance_ok = attendance >= 75
    if marks_ok and average_ok and attendance_ok:
        return average, "Eligible"
    return average, "Not Eligible"

try:
    data = input("Enter marks and attendance: ").split()
    if len(data) != 4:
        raise ValueError("please enter exactly four values")
    m1, m2, m3, attendance = [float(value) for value in data]
    result = evaluate(m1, m2, m3, attendance)
    print("Average:", round(result[0], 2))
    print("Status:", result[1])
except ValueError as error:
    print("Invalid input:", error)
