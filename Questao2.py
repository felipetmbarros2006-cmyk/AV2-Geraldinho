from pulp import *


prob = LpProblem("Transporte", LpMinimize)


x11 = LpVariable("D1_C1", lowBound=0)
x12 = LpVariable("D1_C2", lowBound=0)
x13 = LpVariable("D1_C3", lowBound=0)
x21 = LpVariable("D2_C1", lowBound=0)
x22 = LpVariable("D2_C2", lowBound=0)
x23 = LpVariable("D2_C3", lowBound=0)


prob += 4*x11 + 6*x12 + 8*x13 + 5*x21 + 4*x22 + 3*x23


prob += x11 + x12 + x13 == 50
prob += x21 + x22 + x23 == 60

prob += x11 + x21 == 30
prob += x12 + x22 == 40
prob += x13 + x23 == 40


prob.solve()


for v in prob.variables():
    print(v.name, "=", v.varValue)

print("Custo mínimo =", value(prob.objective))