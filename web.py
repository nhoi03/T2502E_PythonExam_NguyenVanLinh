from flask import Flask, render_template_string, request
from db import get_connection

app = Flask(__name__)

# Giao diện CSS hiện đại kiểu Dashboard Y tế
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>Hệ Thống Quản Lý Y Tế - Sem3</title>
    <style>
        :root { --primary: #2563eb; --success: #16a34a; --bg: #f8fafc; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: var(--bg); margin: 0; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .card { background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); width: 100%; max-width: 450px; }
        h2 { color: #1e293b; text-align: center; margin-bottom: 1.5rem; border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; }
        .form-group { margin-bottom: 1rem; }
        label { display: block; margin-bottom: 5px; font-weight: 600; color: #475569; }
        input, select { width: 100%; padding: 12px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box; transition: border 0.3s; }
        input:focus { border-color: var(--primary); outline: none; box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1); }
        button { width: 100%; padding: 12px; background: var(--primary); color: white; border: none; border-radius: 6px; font-size: 1rem; font-weight: bold; cursor: pointer; margin-top: 10px; transition: 0.3s; }
        button:hover { background: #1d4ed8; transform: translateY(-1px); }
        .alert { padding: 10px; border-radius: 6px; text-align: center; margin-top: 15px; font-weight: 500; }
        .alert-success { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; }
    </style>
</head>
<body>
    <div class="card">
        <h2>🏥 Đăng Ký Bệnh Nhân</h2>
        <form method="POST">
            <div class="form-group">
                <label>Họ và Tên</label>
                <input type="text" name="name" placeholder="Ví dụ: Nguyễn Văn A" required>
            </div>
            <div class="form-group">
                <label>Ngày sinh</label>
                <input type="date" name="dob" required>
            </div>
            <div class="form-group">
                <label>Giới tính</label>
                <select name="gender">
                    <option value="Male">Nam (Male)</option>
                    <option value="Female">Nữ (Female)</option>
                    <option value="Other">Khác</option>
                </select>
            </div>
            <div class="form-group">
                <label>Địa chỉ</label>
                <input type="text" name="address" placeholder="Ví dụ: Hà Nội" required>
            </div>
            <button type="submit">Xác Nhận Lưu Hệ Thống</button>
        </form>
        {% if msg %}
            <div class="alert alert-success">{{ msg }}</div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    msg = ""
    if request.method == 'POST':
        name = request.form['name']
        dob = request.form['dob']
        gender = request.form['gender']
        address = request.form['address']
        
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO patients (full_name, date_of_birth, gender, address) VALUES (%s,%s,%s,%s)", 
                               (name, dob, gender, address))
                conn.commit()
                msg = f"✅ Bệnh nhân {name} đã được thêm thành công!"
            except Exception as e:
                msg = f"❌ Lỗi: {str(e)}"
            finally:
                conn.close()
            
    return render_template_string(HTML_TEMPLATE, msg=msg)

if __name__ == '__main__':
    # Nhớ dùng port 5000 và chạy bằng Python của Laragon nếu cần
    app.run(debug=True, port=5000)