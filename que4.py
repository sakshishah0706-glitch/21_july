
#. Program to Calculate Total Marks, Percentage, and Average of Five Subjects
s1 = float(input("Enter marks of math: "))
s2 = float(input("Enter marks of English: "))
s3 = float(input("Enter marks of Hindi: "))
s4 = float(input("Enter marks of Gujarati: "))
s5 = float(input("Enter marks of Grammar: "))

total = s1 + s2 + s3 + s4 + s5
average = total / 5
percentage = (total / 500) * 100

print("Total Marks =", total)
print("Average =", average)
print("Percentage =", percentage, "%")