from ortools.sat.python import cp_model

# Aufgabe 2 a)
# 100 bushels of corn are shared among 100 people: every man gets 3,
# every woman 2 and every child 1/2 bushel. There are five times as many
# women as men. How many men, women and children are there?

model = cp_model.CpModel()

men = model.new_int_var(0, 100, "men")
women = model.new_int_var(0, 100, "women")
children = model.new_int_var(0, 100, "children")

model.add(men + women + children == 100)

# 3 * men + 2 * women + 1/2 * children == 100
# CP-SAT only knows integers, so we multiply both sides by 2
model.add(6 * men + 4 * women + children == 200)

model.add(women == 5 * men)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(f"men = {solver.value(men)}, women = {solver.value(women)}, "
          f"children = {solver.value(children)}")
else:
    print("no solution found")
