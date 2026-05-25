# Simple Medical Expert System

## Project Description
This project is a rule-based medical expert system developed using knowledge representation techniques in Python.

The system identifies possible illnesses based on symptoms entered by the user.

---

## Objectives
- Represent knowledge using facts and rules
- Design a rule-based expert system
- Apply logical inference
- Demonstrate knowledge representation concepts

---

## Symptoms Used
1. Fever
2. Headache
3. Cough
4. Chest Pain
5. Sneezing
6. Runny Nose
7. Fatigue
8. Sore Throat
9. Vomiting
10. Diarrhea

---

## Diseases Detected
- Malaria
- Pneumonia
- Flu
- Food Poisoning

---

## Rules Applied
- IF Fever AND Headache AND Fatigue → Malaria
- IF Cough AND Chest Pain AND Fatigue → Pneumonia
- IF Sneezing AND Runny Nose AND Sore Throat → Flu
- IF Vomiting AND Diarrhea AND Fatigue → Food Poisoning

---

## Technologies Used
- Python
- JSON
- Knowledge Representation
- Rule-Based Inference

---

## How to Run the Program

### Step 1
Clone the repository:

```bash
git clone <repository-link>
```

### Step 2
Open the project folder.

### Step 3
Run:

```bash
python main.py
```

---

## Sample Output

Example:

```text
Enter symptoms separated by commas:
Fever, Headache, Fatigue

Possible Disease(s):
- Malaria
```

Screenshots are available inside the `screenshots` folder.

---

## Project Structure

```text
APT3020-Knowledge-Representation-Lab/
│
├── README.md
├── main.py
├── knowledge_base.json
├── semantic_network.png
├── screenshots/
│   └── output.png
└── docs/
    └── report.pdf
```

---