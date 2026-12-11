#load hospital.csv data into the hospitals table

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/hospitals.csv'
INTO TABLE hospitals
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(HospitalName, Address, SizeBeds, HospitalType, EmergencyServices, AccreditationYear,Accreditation_status);

#insert two additional hospitals

INSERT INTO hospitals
(
    hospital_name,
    addres,
    beds,
    hospital_type,
    emergency_services,
    accreditation_year,
    accreditation_status 
)
VALUES
(
'Exeter Royal Hospital',
'Barrack Road, Exeter EX2 5DW',
650,
'Teaching',
Yes,
2020,
'Accredited'
),

(
'Plymouth University Hospital',
'Derriford Road, Plymouth PL6 8DH',
950,
'Teaching',
Yes,
2021,
'Accredited'
);
      
