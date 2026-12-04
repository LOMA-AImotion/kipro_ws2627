from ortools.sat.python import cp_model

# Aufgabe 1 d)
# x in 0..10, x divisible by 4, minimize (x - 7)^2

model = cp_model.CpModel()

x = model.new_int_var(0, 10, "x")

# x % 4 == 0: CP-SAT has no % operator on variables, but add_modulo_equality
model.add_modulo_equality(0, x, 4)

# (x - 7)^2: CP-SAT cannot square an expression directly, so we introduce
# d = x - 7 (in -7..3) and sq = d * d (in 0..49)
d = model.new_int_var(-7, 3, "d")
model.add(d == x - 7)
sq = model.new_int_var(0, 49, "sq")
model.add_multiplication_equality(sq, [d, d])

model.minimize(sq)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status == cp_model.OPTIMAL:
    print(f"x = {solver.value(x)}, (x - 7)^2 = {solver.value(sq)}")
else:
    print("no solution found")
