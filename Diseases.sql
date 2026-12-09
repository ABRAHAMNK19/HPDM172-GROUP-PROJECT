CREATE TABLE Diseases (
    disease_id INT AUTO_INCREMENT PRIMARY KEY,
    disease_name VARCHAR(150) NOT NULL,
    medication_name VARCHAR(150),
    doctor_speciality VARCHAR(100)
);
INSERT INTO Diseases (disease_name, medication_name, doctor_speciality)
VALUES
('Pain and Fever', 'Paracetamol', 'General Medicine'),
('Inflammation', 'Ibuprofen', 'Rheumatology'),
('Bacterial Infection', 'Amoxicillin', 'Infectious Diseases'),
('Type 2 Diabetes', 'Metformin', 'Endocrinology'),
('High Cholesterol', 'Atorvastatin', 'Cardiology'),
('Acid Reflux', 'Omeprazole', 'Gastroenterology'),
('Hypertension', 'Amlodipine', 'Cardiology'),
('Allergies', 'Cetirizine', 'Allergy and Immunology'),
('Allergies', 'Loratadine', 'Allergy and Immunology'),
('Asthma', 'Salbutamol', 'Pulmonology'),
('Bacterial Infection', 'Azithromycin', 'Infectious Diseases'),
('Bacterial Infection', 'Ciprofloxacin', 'Infectious Diseases'),
('Bacterial Infection', 'Doxycycline', 'Infectious Diseases'),
('Hypertension', 'Losartan', 'Cardiology'),
('Hypertension', 'Ramipril', 'Cardiology'),
('Heart Disease', 'Bisoprolol', 'Cardiology'),
('Fluid Retention', 'Furosemide', 'Nephrology'),
('Inflammation', 'Prednisolone', 'Rheumatology'),
('Hypothyroidism', 'Levothyroxine', 'Endocrinology'),
('Depression', 'Fluoxetine', 'Psychiatry'),
('Depression', 'Sertraline', 'Psychiatry'),
('Blood Clots', 'Warfarin', 'Hematology'),
('Heart Disease', 'Aspirin', 'Cardiology'),
('Nausea and Vomiting', 'Ondansetron', 'Gastroenterology'),
('Acid Reflux', 'Lansoprazole', 'Gastroenterology'),
('Nerve Pain', 'Gabapentin', 'Neurology'),
('Moderate Pain', 'Tramadol', 'General Medicine'),
('Heart Disease', 'Clopidogrel', 'Cardiology'),
('Type 2 Diabetes', 'Insulin glargine', 'Endocrinology'),
('Vitamin D Deficiency', 'Vitamin D3', 'General Medicine');
SELECT * FROM Diseases;
