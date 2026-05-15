import mysql.connector


DB_CONFIG = {
    "host": "localhost",
    "port": 3307,
    "user": "root",
    "password": "123456" 
}

def get_connection(include_db=True):
    try:
        config = DB_CONFIG.copy()
        if include_db:
            config["database"] = "medical_service"
        
        conn = mysql.connector.connect(**config)
        return conn
    except mysql.connector.Error as err:
        print(f"Lỗi: {err}")
        return None