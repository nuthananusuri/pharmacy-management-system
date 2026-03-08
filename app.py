from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Secure Database Connection Function
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anusuri@",
        database="pharmacy_management"
    )

# --- HOME DASHBOARD ---
@app.route('/')
def home():
    return render_template('index.html')

# --- DOCTOR ROUTES ---
@app.route('/doctors')
def doctors():
    # Fetch existing doctors to display on the page
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Doctor")
    doctors_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('doctors.html', doctors=doctors_list)

# (Leave the @app.route('/add_doctor'...) block exactly as it is!)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    if request.method == 'POST':
        phys_id = request.form['phys_id']
        first_name = request.form['first_name']
        middle_name = request.form['middle_name']
        last_name = request.form['last_name']
        speciality = request.form['speciality']

        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Parameterized query to prevent SQL Injection
        sql = """INSERT INTO Doctor (Phys_id, First_name, Middle_name, Last_name, Speciality) 
                 VALUES (%s, %s, %s, %s, %s)"""
        values = (phys_id, first_name, middle_name, last_name, speciality)
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return redirect('/')
    # --- PATIENT ROUTES ---

@app.route('/patients')
def patients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Patient")
    patients_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('patients.html', patients=patients_list)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    if request.method == 'POST':
        patient_id = request.form['patient_id']
        first_name = request.form['first_name']
        middle_name = request.form['middle_name']
        last_name = request.form['last_name']
        sex = request.form['sex']
        contact_no = request.form['contact_no']
        address = request.form['address']

        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Parameterized query for security
        sql = """INSERT INTO Patient (Patient_id, First_name, Middle_name, Last_name, Sex, Contact_no, Address) 
                 VALUES (%s, %s, %s, %s, %s, %s, %s)"""
        values = (patient_id, first_name, middle_name, last_name, sex, contact_no, address)
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return redirect('/patients')
    # --- DRUG ROUTES ---

@app.route('/drugs')
def drugs():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Drug")
    drugs_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('drugs.html', drugs=drugs_list)

@app.route('/add_drug', methods=['POST'])
def add_drug():
    if request.method == 'POST':
        trade_name = request.form['trade_name']

        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Parameterized query for security
        sql = "INSERT INTO Drug (Trade_name) VALUES (%s)"
        values = (trade_name,)
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return redirect('/drugs')
    # --- PRESCRIPTION ROUTES ---

@app.route('/prescriptions')
def prescriptions():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch all data needed for the dropdowns
    cursor.execute("SELECT * FROM Doctor")
    doctors = cursor.fetchall()
    
    cursor.execute("SELECT * FROM Patient")
    patients = cursor.fetchall()
    
    cursor.execute("SELECT * FROM Drug")
    drugs = cursor.fetchall()
    
    # Fetch existing prescriptions
    cursor.execute("SELECT * FROM Prescription")
    prescriptions_list = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('prescriptions.html', doctors=doctors, patients=patients, drugs=drugs, prescriptions=prescriptions_list)

@app.route('/add_prescription', methods=['POST'])
def add_prescription():
    if request.method == 'POST':
        phys_id = request.form['phys_id']
        patient_id = request.form['patient_id']
        trade_name = request.form['trade_name']
        presc_date = request.form['date']
        quantity = request.form['quantity']

        conn = get_db_connection()
        cursor = conn.cursor()
        
        sql = """INSERT INTO Prescription (Phys_id, Patient_id, Trade_name, Prescription_Date, Quantity) 
                 VALUES (%s, %s, %s, %s, %s)"""
        values = (phys_id, patient_id, trade_name, presc_date, quantity)
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return redirect('/prescriptions')
    # --- PHARMACY & EMPLOYEE ROUTES ---

@app.route('/staff')
def staff():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch data for dropdowns and display
    cursor.execute("SELECT * FROM Pharmacy")
    pharmacies = cursor.fetchall()
    
    cursor.execute("SELECT * FROM Employee")
    employees = cursor.fetchall()
    
    # Join Work with Employee to get readable names instead of just IDs
    cursor.execute("""
        SELECT w.Work_id, e.Name as Employee_Name, w.Pharmacy_Name, w.Shift_start, w.Shift_end 
        FROM Work w 
        JOIN Employee e ON w.Employee_id = e.Id
    """)
    schedules = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('staff.html', pharmacies=pharmacies, employees=employees, schedules=schedules)

@app.route('/add_pharmacy', methods=['POST'])
def add_pharmacy():
    name = request.form['name']
    address = request.form['address']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Pharmacy (Name, Address) VALUES (%s, %s)", (name, address))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/staff')

@app.route('/add_employee', methods=['POST'])
def add_employee():
    emp_id = request.form['emp_id']
    name = request.form['name']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Employee (Id, Name) VALUES (%s, %s)", (emp_id, name))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/staff')

@app.route('/assign_shift', methods=['POST'])
def assign_shift():
    emp_id = request.form['emp_id']
    pharmacy_name = request.form['pharmacy_name']
    shift_start = request.form['shift_start']
    shift_end = request.form['shift_end']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Work (Employee_id, Pharmacy_Name, Shift_start, Shift_end) VALUES (%s, %s, %s, %s)", 
                   (emp_id, pharmacy_name, shift_start, shift_end))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/staff')
# --- SALES & PRICING ROUTES ---

@app.route('/sales')
def sales():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch data for dropdowns
    cursor.execute("SELECT * FROM Pharmacy")
    pharmacies = cursor.fetchall()
    
    cursor.execute("SELECT * FROM Drug")
    drugs = cursor.fetchall()
    
    # Fetch the current sales catalog
    cursor.execute("SELECT * FROM Sell")
    sales_list = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('sales.html', pharmacies=pharmacies, drugs=drugs, sales=sales_list)

@app.route('/add_sale', methods=['POST'])
def add_sale():
    pharmacy_name = request.form['pharmacy_name']
    trade_name = request.form['trade_name']
    price = request.form['price']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Parameterized query for security
    sql = "INSERT INTO Sell (Pharmacy_Name, Trade_name, Price) VALUES (%s, %s, %s)"
    cursor.execute(sql, (pharmacy_name, trade_name, price))
    conn.commit()
    
    cursor.close()
    conn.close()
    return redirect('/sales')
# --- MANUFACTURER & CONTRACT ROUTES ---

@app.route('/supply')
def supply():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch data for dropdowns
    cursor.execute("SELECT * FROM Manufacturer")
    manufacturers = cursor.fetchall()
    
    cursor.execute("SELECT * FROM Pharmacy")
    pharmacies = cursor.fetchall()
    
    # Join Contract with Manufacturer to get readable names
    cursor.execute("""
        SELECT c.Contract_id, m.Name as Manufacturer_Name, c.Pharmacy_Name, c.Start_date, c.End_date 
        FROM Contract c 
        JOIN Manufacturer m ON c.Company_id = m.Company_id
    """)
    contracts = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('supply.html', manufacturers=manufacturers, pharmacies=pharmacies, contracts=contracts)

@app.route('/add_manufacturer', methods=['POST'])
def add_manufacturer():
    company_id = request.form['company_id']
    name = request.form['name']
    address = request.form['address']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Manufacturer (Company_id, Name, Address) VALUES (%s, %s, %s)", 
                   (company_id, name, address))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/supply')

@app.route('/add_contract', methods=['POST'])
def add_contract():
    company_id = request.form['company_id']
    pharmacy_name = request.form['pharmacy_name']
    start_date = request.form['start_date']
    end_date = request.form['end_date']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Contract (Company_id, Pharmacy_Name, Start_date, End_date) VALUES (%s, %s, %s, %s)", 
                   (company_id, pharmacy_name, start_date, end_date))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/supply')
if __name__ == '__main__':
    app.run(debug=True, port=5000)