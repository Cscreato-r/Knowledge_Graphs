from pgmpy.models import BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Define structure
model = BayesianNetwork([
    ('Rain', 'Traffic'),
    ('Traffic', 'Late')
])

# Define probabilities
cpd_rain = TabularCPD(variable='Rain', variable_card=2,
                      values=[[0.7], [0.3]])  # No Rain, Rain

cpd_traffic = TabularCPD(variable='Traffic', variable_card=2,
                         values=[[0.8, 0.3],
                                 [0.2, 0.7]],
                         evidence=['Rain'],
                         evidence_card=[2])

cpd_late = TabularCPD(variable='Late', variable_card=2,
                      values=[[0.9, 0.4],
                              [0.1, 0.6]],
                      evidence=['Traffic'],
                      evidence_card=[2])

# Add CPDs
model.add_cpds(cpd_rain, cpd_traffic, cpd_late)

# Check model
assert model.check_model()

# Inference
infer = VariableElimination(model)

# Query: Probability of being Late given Rain
result = infer.query(variables=['Late'], evidence={'Rain': 1})
print("\nProbability of being Late given Rain:")
print(result)
