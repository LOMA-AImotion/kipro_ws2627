from ortools.sat.python import cp_model

# Aufgabe 1 a) - c)
# a) read n, create a variable with domain 1..n, solve and print it
# b) an array of n decision variables, each with domain 1..n
# c) the values are increasing: x[i+1] > x[i]

n = int(input("n = "))

model = cp_model.CpModel()

# a) a single variable with domain 1..n
y = model.new_int_var(1, n, "y")

# b) an array of n variables with domain 1..n
x = [model.new_int_var(1, n, f"x_{i + 1}") for i in range(n)]

# c) strictly increasing
for i in range(n - 1):
    model.add(x[i + 1] > x[i])

solver = cp_model.CpSolver()
status = solver.solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(f"y = {solver.value(y)}")
    print(f"x = {[solver.value(v) for v in x]}")
else:
    print("no solution found")
