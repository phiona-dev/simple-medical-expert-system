import json

# Load knowledge base
with open("knowledge_base.json", "r") as file:
    knowledge_base = json.load(file)

rules = knowledge_base["rules"]
valid_symptoms = knowledge_base["symptoms"]

print("=== MEDICAL EXPERT SYSTEM ===")
print("\nAvailable Symptoms:")

for symptom in valid_symptoms:
    print("-", symptom)

# User input
user_input = input(
    "\nEnter symptoms separated by commas:\n"
)

# Convert input into list
user_symptoms = [
    symptom.strip().title()
    for symptom in user_input.split(",")
]

# Input validation
invalid = []

for symptom in user_symptoms:
    if symptom not in valid_symptoms:
        invalid.append(symptom)

if invalid:
    print("\nInvalid symptoms entered:")
    for item in invalid:
        print("-", item)

else:
    # Inference engine
    diagnosis = []

    for disease, symptoms in rules.items():
        if all(symptom in user_symptoms for symptom in symptoms):
            diagnosis.append(disease)

    # Display results
    if diagnosis:
        print("\nPossible Disease(s):")
        for disease in diagnosis:
            print("-", disease)
    else:
        print("\nNo matching disease found.")