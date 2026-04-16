from pulp import *


prob = LpProblem("Maximizar_Lucro", LpMaximize)

x = LpVariable("A", lowBound=0)
y = LpVariable("B", lowBound=0)


prob += 20*x + 30*y


prob += x + 2*y <= 6
prob += x + y <= 4
prob += x - y <= 2.5


prob.solve()


print("A =", value(x))
print("B =", value(y))
print("Lucro =", value(prob.objective))