# Generate lab results for MySQL
# Columns: lab_result_id, patient_id, doctor_id, test_type, result_value, result_status, test_date
=======
# Generating lab results data for lab results table

import random
from datetime import datetime, timedelta

# Fixed seed so re-running gives the same file (remove for different data each time)
random.seed(42)

NUM_RESULTS = 1000
NUM_PATIENTS = 600   # patient_id 1..600
NUM_DOCTORS = 100    # doctor_id 1..100
BATCH_SIZE = 500     # rows per INSERT statement

# Only the test types used in labresults.py
test_types = [
    "Blood Test",
    "Urine Test",
    "MRI Scan",
    "CT Scan",
    "X-Ray",
    "Cholesterol Test",
    "Blood Glucose Test",
    "COVID-19 Test",
    "Liver Function Test",
    "Kidney Function Test",
]

# Possible (result_value, result_status) outcomes for each kind of test.
# Same result values as labresults.py, but each status matches its value.
lab_outcomes = [
    ("Normal Range", "Normal"),
    ("Above Normal", "Abnormal"),
    ("Below Normal", "Abnormal"),
    ("Follow Up Required", "Abnormal"),
]
scan_outcomes = [
    ("Normal Range", "Normal"),
    ("Negative", "Normal"),
    ("Positive", "Abnormal"),
    ("Follow Up Required", "Abnormal"),
]
covid_outcomes = [
    ("Negative", "Normal"),
    ("Positive", "Abnormal"),
]

outcomes_by_test = {
    "Blood Test": lab_outcomes,
    "Urine Test": lab_outcomes,
    "Cholesterol Test": lab_outcomes,
    "Blood Glucose Test": lab_outcomes,
    "Liver Function Test": lab_outcomes,
    "Kidney Function Test": lab_outcomes,
    "MRI Scan": scan_outcomes,
    "CT Scan": scan_outcomes,
    "X-Ray": scan_outcomes,
    "COVID-19 Test": covid_outcomes,
}

# Test dates fall between these dates
start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 11, 15)
date_span_days = (end_date - start_date).days

rows = []
for lab_result_id in range(1, NUM_RESULTS + 1):
    patient_id = random.randint(1, NUM_PATIENTS)
    doctor_id = random.randint(1, NUM_DOCTORS)
    test_type = random.choice(test_types)
    result_value, result_status = random.choice(outcomes_by_test[test_type])
    test_date = start_date + timedelta(days=random.randint(0, date_span_days))

    rows.append(
        f"({lab_result_id},{patient_id},{doctor_id},'{test_type}',"
        f"'{result_value}','{result_status}','{test_date:%Y-%m-%d}')"
    )

# Create lab_results_new.sql in mysqldump style (multi-row INSERTs)
with open("lab_results_new.sql", "w", encoding="utf-8") as f:
    f.write("LOCK TABLES `labresults` WRITE;\n")
    f.write("/*!40000 ALTER TABLE `labresults` DISABLE KEYS */;\n")

    for i in range(0, len(rows), BATCH_SIZE):
        batch = rows[i:i + BATCH_SIZE]
        f.write(
            "INSERT INTO `labresults` "
            "(lab_result_id, patient_id, doctor_id, test_type, result_value, result_status, test_date) "
            "VALUES " + ",".join(batch) + ";\n"
        )

    f.write("/*!40000 ALTER TABLE `labresults` ENABLE KEYS */;\n")
    f.write("UNLOCK TABLES;\n")

print(f"{NUM_RESULTS} lab results generated successfully.")
print("File created: lab_results.sql")
