from db import get_connection

def init_database():
    conn = get_connection(include_db=False)
    if not conn: return
    
    cursor = conn.cursor()
    
    cursor.execute("CREATE DATABASE IF NOT EXISTS medical_service")
    cursor.execute("USE medical_service")
    
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INT AUTO_INCREMENT PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            date_of_birth DATE NOT NULL,
            gender VARCHAR(10) NOT NULL,
            address VARCHAR(255)
        )
    """)
    
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            doctor_id INT AUTO_INCREMENT PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            specialization VARCHAR(100) NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            appointment_id INT AUTO_INCREMENT PRIMARY KEY,
            patient_id INT,
            doctor_id INT,
            appointment_date DATETIME,
            reason VARCHAR(255),
            status VARCHAR(50) DEFAULT 'pending',
            FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
            FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
        )
    """)
    
    print("Khởi tạo Database và Bảng thành công!")
    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    init_database()