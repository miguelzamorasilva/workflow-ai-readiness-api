process = {
    "process_name": "Customer address change",
    "country": "Mexico",
    "monthly_volume": 2400,
    "average_handling_minutes": 8,
    "manual_steps": 6,
    "systems_involved": 2,
    "structured_input": True,
    "requires_human_decision": False,
    "exception_rate": 0.05,
    "data_sensitivity": "medium"
}

print(process)
print(process["process_name"])
print(process["country"])

score = 0

if process["monthly_volume"] > 1000:
    score += 20

if process["structured_input"] == True:
    score += 20

if process["exception_rate"] < 0.10:
    score += 20

if process["requires_human_decision"] == False:
    score += 20

if process["systems_involved"] <= 3:
    score += 10

if process["manual_steps"] >= 5:
    score += 10

if score <= 39:
    readiness_level = "low_automation_potential"
elif score <= 69:
    readiness_level = "medium_automation_potential"
else:
    readiness_level = "high_automation_potential"

print("Readiness Score:", score)
print("Readiness Level:", readiness_level)