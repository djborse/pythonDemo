"""
Task 1: Create a Dictionary of Student Marks

Problem Statement: Write a Python program that:
1.   Creates a dictionary where student names are keys and their marks are values.
2.   Asks the user to input a student's name.
3.   Retrieves and displays the corresponding marks.
4.   If the student’s name is not found, display an appropriate message.

"""

students={"Alice":82,
          "Peter":70,
          "Harry":95,
          "David":80,
          "Ryan":70,
          }

Name = input("Enter Student's Name: ")
if(Name in students.keys()):
    print(f"{Name}'s Marks: {students[Name]}")
else:
    print("Student Not Found")