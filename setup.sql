-- Create and use the database
CREATE DATABASE IF NOT EXISTS pharmacy_management;
USE pharmacy_management;

-- 1. Create Parent Tables (No Foreign Keys)
CREATE TABLE IF NOT EXISTS Doctor (
    Phys_id VARCHAR(20) PRIMARY KEY,
    First_name VARCHAR(50) NOT NULL,
    Middle_name VARCHAR(50),
    Last_name VARCHAR(50) NOT NULL,
    Speciality VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS Patient (
    Patient_id VARCHAR(20) PRIMARY KEY,
    First_name VARCHAR(50) NOT NULL,
    Middle_name VARCHAR(50),
    Last_name VARCHAR(50) NOT NULL,
    Sex VARCHAR(10),
    Contact_no VARCHAR(15),
    Address TEXT
);

CREATE TABLE IF NOT EXISTS Drug (
    Trade_name VARCHAR(100) PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS Pharmacy (
    Name VARCHAR(100) PRIMARY KEY,
    Address TEXT
);

CREATE TABLE IF NOT EXISTS Employee (
    Id VARCHAR(20) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS Manufacturer (
    Company_id VARCHAR(20) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Address TEXT
);

-- 2. Create Linking Tables (With Foreign Keys)
CREATE TABLE IF NOT EXISTS Prescription (
    Prescription_id INT AUTO_INCREMENT PRIMARY KEY,
    Phys_id VARCHAR(20),
    Patient_id VARCHAR(20),
    Trade_name VARCHAR(100),
    Prescription_Date DATE,
    Quantity INT,
    FOREIGN KEY (Phys_id) REFERENCES Doctor(Phys_id),
    FOREIGN KEY (Patient_id) REFERENCES Patient(Patient_id),
    FOREIGN KEY (Trade_name) REFERENCES Drug(Trade_name)
);

CREATE TABLE IF NOT EXISTS Work (
    Work_id INT AUTO_INCREMENT PRIMARY KEY,
    Employee_id VARCHAR(20),
    Pharmacy_Name VARCHAR(100),
    Shift_start TIME,
    Shift_end TIME,
    FOREIGN KEY (Employee_id) REFERENCES Employee(Id),
    FOREIGN KEY (Pharmacy_Name) REFERENCES Pharmacy(Name)
);

CREATE TABLE IF NOT EXISTS Sell (
    Sell_id INT AUTO_INCREMENT PRIMARY KEY,
    Pharmacy_Name VARCHAR(100),
    Trade_name VARCHAR(100),
    Price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (Pharmacy_Name) REFERENCES Pharmacy(Name),
    FOREIGN KEY (Trade_name) REFERENCES Drug(Trade_name)
);

CREATE TABLE IF NOT EXISTS Contract (
    Contract_id INT AUTO_INCREMENT PRIMARY KEY,
    Company_id VARCHAR(20),
    Pharmacy_Name VARCHAR(100),
    Start_date DATE,
    End_date DATE,
    FOREIGN KEY (Company_id) REFERENCES Manufacturer(Company_id),
    FOREIGN KEY (Pharmacy_Name) REFERENCES Pharmacy(Name)
);