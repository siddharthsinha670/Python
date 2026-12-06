# Take marks for three subjects as input. Convert each mark into a float, calculate total and average, and print the data types of the inputs after conversion and the calculated results.

bioMarks = input("Enter the marks of biology :")
mathMarks = input("Enter the maths marks :")
histMarks = input("Enter the history marks :")

bioMarks_conv = float(bioMarks)
mathMarks_conv = float(mathMarks)
histMarks_conv = float(histMarks)

total_marks = bioMarks_conv + mathMarks_conv + histMarks_conv
avg_marks = total_marks / 3

print(total_marks,type(total_marks))
print(avg_marks,type(avg_marks))
