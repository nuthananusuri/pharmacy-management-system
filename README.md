# Pharmaceutical Administration & Pharmacy Management System

A full-stack, relational database web application designed to manage the clinical, retail, and supply-chain operations of a pharmacy network. 

This project models complex entity relationships (ER) to track everything from doctor prescriptions to B2B drug manufacturer contracts, ensuring data integrity and secure access.

## 🚀 Tech Stack
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **Backend:** Python 3, Flask Web Framework
* **Database:** MySQL (Relational Database Management System)
* **Connector:** `mysql-connector-python`

## 🛡️ Security Highlights
As a project built with a focus on Cyber Security, this system implements:
* **SQL Injection Prevention:** Strict adherence to parameterized queries (`%s`) for all database insertions and authentications.
* **Role-Based Data Separation:** The database architecture physically separates clinical data (Prescriptions, Patients) from retail data (Sales, Shift Rosters).
* **Data Integrity Enforcement:** Heavy use of Primary/Foreign Key constraints to prevent orphaned records (e.g., a prescription cannot be written for an unregistered drug).

## 📊 Core Modules & Database Schema
The system is built on a fully normalized relational database featuring 7 interconnected modules:

1.  **Doctor Portal (`Doctor` table):** Manages physician records and specialties.
2.  **Patient Portal (`Patient` table):** Tracks patient demographics and contact details.
3.  **Drug Inventory (`Drug` table):** Centralized catalog of pharmaceutical trade names.
4.  **Prescription Core (`Prescription` table):** A linking table joining Doctors, Patients, and Drugs with timestamped records.
5.  **Staff & Locations (`Pharmacy`, `Employee`, and `Work` tables):** Manages retail locations and employee shift rosters.
6.  **Sales & Pricing (`Sell` table):** Tracks the specific retail price of drugs at different pharmacy locations.
7.  **Supply Chain (`Manufacturer` and `Contract` tables):** Manages B2B contracts between drug manufacturers and retail pharmacies.

## 💻 Local Installation Setup (macOS/Linux/Windows)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/pharmacy-management-system.git](https://github.com/YOUR_USERNAME/pharmacy-management-system.git)
   cd pharmacy-management-system
