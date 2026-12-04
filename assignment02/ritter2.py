from ortools.sat.python import cp_model

# Aufgabe 2 b), second part
#   D: Exactly one of us is a knight.
#   E: Exactly two of us are knights.
#   F: We are all knights.
#
# We list all solutions: whatever holds in every solution is what the
# visitor learns for certain.

people = ["D", "E", "F"]

model = cp_model.CpModel()

knight = {p: model.new_bool_var(f"knight_{p}") for p in people}

knights = sum(knight[p] for p in people)

claims = {"D": 1, "E": 2, "F": 3}  # number of knights each person claims

for p in people:
    model.add(knights == claims[p]).only_enforce_if(knight[p])
    model.add(knights != claims[p]).only_enforce_if(~knight[p])


class Printer(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.count = 0

    def on_solution_callback(self):
        self.count += 1
        print(", ".join(f"{p}: {'knight' if self.value(knight[p]) else 'knave'}"
                        for p in people))


solver = cp_model.CpSolver()
solver.parameters.enumerate_all_solutions = True
printer = Printer()
solver.solve(model, printer)
print(f"{printer.count} solution(s)")
