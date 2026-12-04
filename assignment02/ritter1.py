from ortools.sat.python import cp_model

# Aufgabe 2 b), first part
# Knights always tell the truth, knaves always lie.
#   A: Exactly one of us is a knave.
#   B: Exactly two of us are knaves.
#   C: We are all knaves.
#
# A person is a knight exactly when their statement is true:
#   knight[A] <=> (number of knaves == 1), and so on.

people = ["A", "B", "C"]

model = cp_model.CpModel()

# knight[p] == 1 <=> p is a knight, knight[p] == 0 <=> p is a knave
knight = {p: model.new_bool_var(f"knight_{p}") for p in people}

knaves = sum(1 - knight[p] for p in people)

claims = {"A": 1, "B": 2, "C": 3}  # number of knaves each person claims

for p in people:
    # knight -> statement true, knave -> statement false
    model.add(knaves == claims[p]).only_enforce_if(knight[p])
    model.add(knaves != claims[p]).only_enforce_if(~knight[p])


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
