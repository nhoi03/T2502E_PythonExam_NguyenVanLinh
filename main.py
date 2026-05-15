from db import get_connection
from datetime import datetime

def insert_data():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()

    # 2
    print("\n--- NHẬP 3 BỆNH NHÂN ---")
    for i in range(3):
        print(f"Nhập thông tin bệnh nhân thứ {i+1}:")
        data = (
            input("Tên bệnh nhân: "), 
            input("Ngày sinh (YYYY-MM-DD): "), 
            input("Giới tính: "), 
            input("Địa chỉ: ")
        )
        cursor.execute("INSERT INTO patients (full_name, date_of_birth, gender, address) VALUES (%s,%s,%s,%s)", data)

   
    print("\n--- NHẬP 5 BÁC SĨ ---")
    for i in range(5):
        print(f"Nhập thông tin bác sĩ thứ {i+1}:")
        data = (input("Tên bác sĩ: "), input("Chuyên khoa: "))
        cursor.execute("INSERT INTO doctors (full_name, specialization) VALUES (%s,%s)", data)

    # 3 
    print("\n--- NHẬP 3 LỊCH HẸN ---")
    for i in range(3):
        print(f"Nhập lịch hẹn thứ {i+1}:")
        data = (
            input("ID Bệnh nhân: "), 
            input("ID Bác sĩ: "), 
            input("Ngày hẹn (YYYY-MM-DD HH:MM:SS): "), 
            input("Lý do: ")
        )
        cursor.execute("INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason) VALUES (%s,%s,%s,%s)", data)

    conn.commit()
    print("\n✅ Đã lưu dữ liệu thành công!")
    conn.close()

def reports():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    
    # 4
  
    print("\n" + "="*110)
    print("CÂU 4: BÁO CÁO TỔNG HỢP LỊCH HẸN")
    print(f"{'No':<4} {'Patient name':<18} {'Birthday':<12} {'Gender':<8} {'Address':<12} {'Doctor name':<18} {'Reason':<15} {'Date'}")
    print("-" * 110)
    
    cursor.execute("""
        SELECT p.full_name, p.date_of_birth, p.gender, p.address, d.full_name, a.reason, a.appointment_date 
        FROM appointments a 
        JOIN patients p ON a.patient_id = p.patient_id 
        JOIN doctors d ON a.doctor_id = d.doctor_id
    """)
    
    for i, r in enumerate(cursor.fetchall(), 1):
        print(f"{i:<4} {r[0]:<18} {str(r[1]):<12} {r[2]:<8} {r[3]:<12} {r[4]:<18} {r[5]:<15} {str(r[6])}")

    # 5
    today = datetime.now().strftime('%Y-%m-%d')
    print("\n" + "="*110)
    print(f"CÂU 5: LỊCH HẸN HÔM NAY ({today})")
    print(f"{'Address':<12} {'No':<4} {'Patient name':<18} {'Birthday':<12} {'Gender':<8} {'Doctor name':<18} {'Status':<10} {'Note'}")
    print("-" * 110)
    
    cursor.execute("""
        SELECT p.address, p.full_name, p.date_of_birth, p.gender, d.full_name, a.status 
        FROM appointments a 
        JOIN patients p ON a.patient_id = p.patient_id 
        JOIN doctors d ON a.doctor_id = d.doctor_id
        WHERE DATE(a.appointment_date) = %s
    """, (today,))
    
    results_today = cursor.fetchall()
    if not results_today:
        print("Không có lịch hẹn nào trong ngày hôm nay.")
    else:
        for i, r in enumerate(results_today, 1):
            
            print(f"{r[0]:<12} {i:<4} {r[1]:<18} {str(r[2]):<12} {r[3]:<8} {r[4]:<18} {r[5]:<10} {'N/A'}")
    
    conn.close()

if __name__ == "__main__":
    
    insert_data()
    reports()