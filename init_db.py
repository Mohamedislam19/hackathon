"""
Initialize database schema for Hospital Resource Optimization System
Using SQLite - No installation needed!
Run this script to create database and tables
"""
import sqlite3
import os
from datetime import datetime, timedelta

DB_FILE = 'hospital.db'


def create_tables():
    """Create all necessary tables"""
    try:
        # Connect to SQLite database (creates file if doesn't exist)
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Patients table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            priority INTEGER NOT NULL DEFAULT 1,
            department TEXT NOT NULL,
            medical_condition TEXT,
            estimated_stay_days INTEGER DEFAULT 3,
            bed_id INTEGER,
            status TEXT DEFAULT 'pending',
            admission_date DATETIME DEFAULT CURRENT_TIMESTAMP,
            discharge_date DATETIME
        )
        """)
        
        # Resources table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS resources (
            resource_id INTEGER PRIMARY KEY AUTOINCREMENT,
            resource_type TEXT NOT NULL,
            total_capacity INTEGER NOT NULL,
            allocated INTEGER DEFAULT 0,
            status TEXT DEFAULT 'available',
            location TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Beds table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS beds (
            bed_id INTEGER PRIMARY KEY AUTOINCREMENT,
            department TEXT NOT NULL,
            bed_number TEXT NOT NULL,
            status TEXT DEFAULT 'available',
            bed_type TEXT DEFAULT 'standard',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Operating rooms table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS operating_rooms (
            room_id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_number TEXT NOT NULL,
            capacity INTEGER DEFAULT 1,
            is_available INTEGER DEFAULT 1,
            patient_id INTEGER,
            scheduled_time DATETIME,
            duration INTEGER,
            equipment TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        conn.commit()
        print("Tables created successfully")
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")
        return False
    
    return True


def insert_sample_data():
    """Insert sample data for testing"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Insert sample patients
        patients = [
            ('John Doe', 45, 5, 'Emergency', 'Heart Attack', 5),
            ('Jane Smith', 32, 4, 'Orthopedic', 'Fracture', 3),
            ('Bob Johnson', 58, 3, 'Cardiology', 'Hypertension', 7),
            ('Alice Brown', 29, 2, 'Pediatrics', 'Common Cold', 2),
            ('Charlie Davis', 67, 5, 'ICU', 'Pneumonia', 10)
        ]
        
        cursor.executemany("""
        INSERT INTO patients (name, age, priority, department, medical_condition, estimated_stay_days)
        VALUES (?, ?, ?, ?, ?, ?)
        """, patients)
        
        # Insert sample resources
        resources = [
            ('bed', 100, 35, 'available', 'Main Building'),
            ('operating_room', 10, 3, 'available', 'Surgery Wing'),
            ('equipment', 50, 12, 'available', 'Various Locations')
        ]
        
        cursor.executemany("""
        INSERT INTO resources (resource_type, total_capacity, allocated, status, location)
        VALUES (?, ?, ?, ?, ?)
        """, resources)
        
        # Insert sample beds
        departments = ['Emergency', 'ICU', 'Orthopedic', 'Cardiology', 'Pediatrics', 'General']
        bed_data = []
        
        for dept in departments:
            for i in range(1, 16):
                bed_data.append((dept, f"{dept[:3]}-{i:03d}", 'available', 'standard'))
        
        cursor.executemany("""
        INSERT INTO beds (department, bed_number, status, bed_type)
        VALUES (?, ?, ?, ?)
        """, bed_data)
        
        # Insert sample operating rooms
        or_data = [
            ('OR-001', 1, 1, None, None, None, 'Standard Equipment'),
            ('OR-002', 1, 1, None, None, None, 'Advanced Equipment'),
            ('OR-003', 1, 1, None, None, None, 'Standard Equipment'),
            ('OR-004', 1, 1, None, None, None, 'Minimal Equipment'),
            ('OR-005', 1, 1, None, None, None, 'Standard Equipment')
        ]
        
        cursor.executemany("""
        INSERT INTO operating_rooms (room_number, capacity, is_available, patient_id, scheduled_time, duration, equipment)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, or_data)
        
        conn.commit()
        print("Sample data inserted successfully")
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Error inserting sample data: {e}")
        return False
    
    return True


def main():
    """Main initialization function"""
    print("=" * 60)
    print("Hospital Resource Optimization System - SQLite Version")
    print("=" * 60)
    print()
    print("Initializing database...")
    
    if create_tables():
        print("[OK] Tables created")
    else:
        print("[ERROR] Failed to create tables")
        return
    
    print()
    print("Inserting sample data...")
    
    if insert_sample_data():
        print("[OK] Sample data inserted")
    else:
        print("[ERROR] Failed to insert sample data")
    
    print()
    print("=" * 60)
    print("[OK] Database initialization complete!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("  1. Run: python app.py")
    print("  2. Open: http://localhost:5000")
    print()
    print(f"Database file: {os.path.abspath(DB_FILE)}")
    print()


if __name__ == '__main__':
    main()
