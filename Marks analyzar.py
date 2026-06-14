import numpy as np

marks_input = input("write your subject marks with space: ")
marks = np.array([int(x) for x in marks_input.split()])
total = int(input("Total marks: "))

percentage = (np.sum(marks) / total) * 100

print("Total:", np.sum(marks))
print("Average:", round(np.mean(marks), 2))
print("Max:", np.max(marks))
print("Min:", np.min(marks))
print("Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Grade: F")
