import matplotlib.pyplot as plt

names = ["Teja", "Vikas", "Sai"]
marks = [90, 100, 95]

plt.bar(names, marks)

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()