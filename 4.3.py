# The final 2,0 in the exercise is interpreted as 2.0.
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]
positive = list(filter(lambda grade: grade != 2.0, grades))
mean = sum(positive) / len(positive)
print(f'Arithmetic mean for grades <> 2.0 is {mean:.2f}')
