-- Hospital Database Project
-- Medications Table
-- Contributor: Sarah

-- Create the Medications table
CREATE TABLE Medications (
    medication_id INT AUTO_INCREMENT PRIMARY KEY,
    medication_name VARCHAR(150) NOT NULL UNIQUE,
    category VARCHAR(100),
    dosage_form VARCHAR(50)
);

-- Insert 30 medication records
INSERT INTO Medications (medication_name, category, dosage_form)
VALUES
('Paracetamol', 'Analgesic', 'Tablet'),
('Ibuprofen', 'NSAID', 'Tablet'),
('Amoxicillin', 'Antibiotic', 'Capsule'),
('Metformin', 'Antidiabetic', 'Tablet'),
('Atorvastatin', 'Lipid-lowering', 'Tablet'),
('Omeprazole', 'Gastrointestinal', 'Capsule'),
('Amlodipine', 'Antihypertensive', 'Tablet'),
('Cetirizine', 'Antihistamine', 'Tablet'),
('Loratadine', 'Antihistamine', 'Tablet'),
('Salbutamol', 'Bronchodilator', 'Inhaler'),
('Azithromycin', 'Antibiotic', 'Tablet'),
('Ciprofloxacin', 'Antibiotic', 'Tablet'),
('Doxycycline', 'Antibiotic', 'Capsule'),
('Losartan', 'Antihypertensive', 'Tablet'),
('Ramipril', 'Antihypertensive', 'Capsule'),
('Bisoprolol', 'Cardiovascular', 'Tablet'),
('Furosemide', 'Diuretic', 'Tablet'),
('Prednisolone', 'Corticosteroid', 'Tablet'),
('Levothyroxine', 'Thyroid medication', 'Tablet'),
('Fluoxetine', 'Antidepressant', 'Capsule'),
('Sertraline', 'Antidepressant', 'Tablet'),
('Warfarin', 'Anticoagulant', 'Tablet'),
('Aspirin', 'Antiplatelet', 'Tablet'),
('Ondansetron', 'Antiemetic', 'Tablet'),
('Lansoprazole', 'Gastrointestinal', 'Capsule'),
('Gabapentin', 'Neurological', 'Capsule'),
('Tramadol', 'Analgesic', 'Capsule'),
('Clopidogrel', 'Antiplatelet', 'Tablet'),
('Insulin glargine', 'Antidiabetic', 'Injection'),
('Vitamin D3', 'Supplement', 'Capsule');

-- Verify the records
SELECT * FROM Medications;

-- Count the medications
SELECT COUNT(*) AS total_medications
FROM Medications;
