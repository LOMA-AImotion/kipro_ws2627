from ortools.sat.python import cp_model

# Aufgabe 1 e)
# a list of n numbers in 0..9 whose sum equals their product

n = int(input("n = "))

model = cp_model.CpModel()

values = [model.new_int_var(0, 9, f"values_{i + 1}") for i in range(n)]

# the sum is at most 9 * n, so the product must be at most 9 * n as well
product = model.new_int_var(0, 9 * n, "product")
model.add_multiplication_equality(product, values)

model.add(sum(values) == product)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(f"values = {[solver.value(v) for v in values]}")
else:
    print("no solution found")

# The solver usually returns the list of zeros: 0 + ... + 0 == 0 * ... * 0.
# As soon as one number is 0, the product is 0, so the sum must be 0 too:
# the list of zeros is the only solution that contains a 0.
# For a more interesting solution, we exclude it by requiring a positive sum.
model.add(sum(values) >= 1)
status = solver.solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(f"values = {[solver.value(v) for v in values]} (without zeros)")
else:
    print("no solution without zeros")
