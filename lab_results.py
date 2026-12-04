# Generating lab results data for lab results table

import random

# Fixed seed so re-running gives the same file (remove for different data each time)
random.seed(42)

NUM_RESULTS = 1800
NUM_PATIENTS = 600   # patient_id 1..600
NUM_DOCTORS = 100    # doctor_id 1..100

# (test_type_id, test_name, ref_range_low, ref_range_high)
test_types = [
    (1,  "Fasting Glucose",   3.90,   5.50),
    (2,  "HbA1c",             20.00,  42.00),
    (3,  "Haemoglobin",       120.00, 170.00),
    (4,  "White Cell Count",  4.00,   11.00),
    (5,  "Red Cell Count",    3.80,   5.80),
    (6,  "Platelet Count",    150.00, 400.00),
    (7,  "Total Cholesterol", 0.00,   5.00),
    (8,  "HDL Cholesterol",   1.00,   2.50),
    (9,  "LDL Cholesterol",   0.00,   3.00),
    (10, "Triglycerides",     0.00,   1.70),
    (11, "Sodium",            133.00, 146.00),
    (12, "Potassium",         3.50,   5.30),
    (13, "Creatinine",        45.00,  110.00),
    (14, "Urea",              2.50,   7.80),
    (15, "ALT",               0.00,   40.00),
    (16, "Bilirubin",         0.00,   21.00),
    (17, "TSH",               0.27,   4.20),
    (18, "CRP",               0.00,   5.00),
    (19, "Ferritin",          15.00,  300.00),
    (20, "Vitamin D",         50.00,  175.00),
]


def make_value(low, high):
    """Return (value, note). About 85% inside the range, 15% outside."""
    spread = high - low

    if random.random() < 0.85:
        value = random.uniform(low, high)
        note = "Within normal range"
    else:
        # Ranges starting at 0 can't go below, so those outliers are always high
        go_high = low <= 0 or random.random() < 0.5
        if go_high:
            value = high + random.uniform(0.02, 0.4) * spread
            note = "Above normal range"
        else:
            value = max(0, low - random.uniform(0.02, 0.4) * spread)
            note = "Below normal range"

    return round(value, 2), note


# Create lab_results.sql
with open("lab_results.sql", "w", encoding="utf-8") as f:

    for lab_result_id in range(1, NUM_RESULTS + 1):

        patient_id = random.randint(1, NUM_PATIENTS)
        doctor_id = random.randint(1, NUM_DOCTORS)
        test_type_id, test_name, low, high = random.choice(test_types)
        value, note = make_value(low, high)

        f.write(
            f"INSERT INTO lab_results "
            f"(lab_result_id, patient_id, doctor_id, test_type_id, test_name, results_value, notes) "
            f"VALUES ({lab_result_id}, {patient_id}, {doctor_id}, {test_type_id}, "
            f"'{test_name}', {value}, '{note}');\n"
        )

print(f"{NUM_RESULTS} lab results generated successfully.")
print("File created: lab_results.sql")
