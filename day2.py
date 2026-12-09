# DAY 2 — DATA TYPES, COMPARISONS, AND SEQUENCES

# Topic 1 — Data Types and type()

"""1. Display the Python type of each value: 25, 25.0, the text "25",
   and the Boolean value True."""

x = 25
y = 25.0
z = "25"
a = True

print(type(x))
print(type(y))
print(type(z))
print(type(a))


"""2. Create a complex number with real part 10 and imaginary part 5.
   Display its type, its real part, and its imaginary part."""

num = 10 + 5j

print(type(num))
print(num.real)
print(num.imag)


"""3. Display the types of the Boolean value False and the text "False"."""

print(type("False"))
print(type(False))


"""4. Give a variable the number 10 and display its type. Give the same
   variable the text "Ten" and display its type again."""

x = 10
print(type(x))

x = "Ten"
print(type(x))


# Topic 2 — Boolean Values and Comparison Operators

"""5. Two students scored 75 and 60. Display whether the scores are equal."""

stu1 = 75
stu2 = 60

print(stu1 == stu2)


"""6. Two files are 8 MB and 5 MB. Display whether their sizes are different."""

fileA = 8
fileB = 5

print(fileA != fileB)


"""7. Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita
   and whether Anita is older than Ravi."""

ravi = 20
anita = 22

print(ravi < anita)
print(anita > ravi)


"""8. A student scored 40 and the pass mark is 40. Display whether the
   score is greater than or equal to the pass mark."""

score = 40
pass_mark = 40

print(score >= pass_mark)


"""9. A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's
   weight is less than or equal to the limit."""

bag_weight = 15
max_weight = 15

print(bag_weight <= max_weight)


# Topic 3 — Order, Indexing, Slicing, and Length

"""Use these names in order for questions 10–14:
   Raju, Ram, Krishna, Arun, John."""

"""10. Store the names in a list and display them in the given order."""

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

print(names)


"""11. Display the third name using a positive index."""

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

print(names[2])


"""12. Display the second-last name using a negative index."""

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

print(names[-2])


"""13. Use one slice to display the first three names, then another
   slice to display the last two names."""

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

first_three = names[0:3]
last_two = names[3:5]

print(first_three)
print(last_two)


"""14. Display the total number of names. Then display the first name
   using indexing and a one-item list containing it using slicing.
   Show the type of both results."""

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

print(len(names))
print(names[0])
print(type(names[0]))
print(names[0:1])
print(type(names[0:1]))
