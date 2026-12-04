from ortools.sat.python import cp_model

# Distribute party preparation tasks among A and B such that the person who
# works longest finishes as early as possible (minimize the makespan).
#
#   minimize   max_{i in {A,B}}  sum_{t in T} x[i,t] * c[t]
#   subject to sum_{i in {A,B}} x[i,t] = 1     for all t in T
#              x[i,t] in {0,1}                 for all t in T, i in {A,B}

people = ["A", "B"]
tasks = ["installing beer tap", "setting up music", "baking pretzels",
         "designing flyers", "renting car"]
costs = [20, 30, 60, 15, 25]  # c_t in minutes

P = range(len(people))
T = range(len(tasks))

model = cp_model.CpModel()

# decision variables: x[i][t] == 1  <=>  person i does task t
x = [[model.new_bool_var(f"x_{people[i]}_{t + 1}") for t in T] for i in P]

# every task is done by exactly one person
for t in T:
    model.add(sum(x[i][t] for i in P) == 1)

# workload of each person: sum_t x[i,t] * c_t
load = [model.new_int_var(0, sum(costs), f"load_{people[i]}") for i in P]
for i in P:
    model.add(load[i] == sum(x[i][t] * costs[t] for t in T))

# max over persons: CP-SAT offers add_max_equality
makespan = model.new_int_var(0, sum(costs), "makespan")
model.add_max_equality(makespan, load)

model.minimize(makespan)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    # print the 0/1 matrix as on the slide
    print("    " + " ".join(f"{t + 1}" for t in T))
    for i in P:
        print(f"{people[i]}:  " + " ".join(str(solver.value(x[i][t])) for t in T))
    print()
    for i in P:
        done = [tasks[t] for t in T if solver.value(x[i][t])]
        print(f"{people[i]} ({solver.value(load[i])} mins): {', '.join(done)}")
    print(f"makespan = {solver.objective_value:.0f} mins")
else:
    print("no solution found")
