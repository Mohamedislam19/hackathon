"""
Database connection and utilities for Hospital Resource Optimization System
Using SQLite - No installation needed!
"""
import sqlite3
import os
from contextlib import contextmanager

# Database file path
DB_FILE = 'hospital.db'


class Database:
    """Database connection handler for SQLite"""
    
    def __init__(self):
        self.connection = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = sqlite3.connect(DB_FILE)
            # Enable dictionary-like access to rows
            self.connection.row_factory = sqlite3.Row
            print(f"Successfully connected to SQLite database: {DB_FILE}")
            return True
        except sqlite3.Error as e:
            print(f"Error connecting to SQLite: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("SQLite connection closed")
    
    @contextmanager
    def get_cursor(self):
        """Context manager for database cursor"""
        if not self.connection:
            self.connect()
        cursor = self.connection.cursor()
        try:
            yield cursor
            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            print(f"Error: {e}")
            raise
        finally:
            cursor.close()
    
    def execute_query(self, query, params=None):
        """Execute a query and return results"""
        try:
            if not self.connection:
                self.connect()
            
            # Convert MySQL placeholders (%s) to SQLite placeholders (?)
            query = query.replace('%s', '?')
            
            cursor = self.connection.cursor()
            cursor.execute(query, params or ())
            
            if query.strip().upper().startswith('SELECT'):
                # Fetch results as dictionaries
                rows = cursor.fetchall()
                result = [dict(row) for row in rows]
                cursor.close()
                return result
            else:
                self.connection.commit()
                cursor.close()
                return True
        except sqlite3.Error as e:
            print(f"Error executing query: {e}")
            return None
    
    def get_connection(self):
        """Get the database connection"""
        if not self.connection:
            self.connect()
        return self.connection


# Global database instance
db = Database()


def get_patients():
    """Get all patients from database"""
    query = """
    SELECT * FROM patients 
    WHERE status != 'discharged'
    ORDER BY priority DESC, admission_date ASC
    """
    return db.execute_query(query)


def get_resources():
    """Get all resources from database"""
    query = """
    SELECT 
        resource_id,
        resource_type,
        total_capacity,
        allocated,
        (total_capacity - allocated) as available,
        status
    FROM resources
    ORDER BY resource_type, resource_id
    """
    return db.execute_query(query)


def get_operating_rooms():
    """Get operating room availability"""
    query = """
    SELECT * FROM operating_rooms
    WHERE is_available = 1
    ORDER BY room_number
    """
    return db.execute_query(query)


def get_beds():
    """Get bed availability by department"""
    query = """
    SELECT 
        bed_id,
        department,
        bed_number,
        status,
        CASE 
            WHEN status = 'available' THEN 1
            ELSE 0
        END as is_available
    FROM beds
    ORDER BY department, bed_number
    """
    return db.execute_query(query)


def add_patient(name, age, priority, department, medical_condition, estimated_stay_days):
    """Add a new patient"""
    query = """
    INSERT INTO patients (name, age, priority, department, medical_condition, estimated_stay_days, status)
    VALUES (%s, %s, %s, %s, %s, %s, 'pending')
    """
    return db.execute_query(query, (name, age, priority, department, medical_condition, estimated_stay_days))


def allocate_bed(patient_id, bed_id):
    """Allocate a bed to a patient"""
    # Update patient
    query1 = """
    UPDATE patients 
    SET bed_id = %s, status = 'admitted'
    WHERE patient_id = %s
    """
    db.execute_query(query1, (bed_id, patient_id))
    
    # Update bed
    query2 = """
    UPDATE beds 
    SET status = 'occupied'
    WHERE bed_id = %s
    """
    return db.execute_query(query2, (bed_id,))


def schedule_or(patient_id, room_id, scheduled_time, duration):
    """Schedule operating room"""
    query = """
    UPDATE operating_rooms 
    SET is_available = 0, patient_id = %s, scheduled_time = %s, duration = %s
    WHERE room_id = %s
    """
    return db.execute_query(query, (patient_id, scheduled_time, duration, room_id))


def get_analytics_data(start_date=None, end_date=None):
    """Get analytics data for visualization"""
    query = """
    SELECT 
        DATE(admission_date) as date,
        COUNT(*) as patient_count,
        AVG(priority) as avg_priority,
        department,
        status
    FROM patients
    WHERE 1=1
    """
    params = []
    
    if start_date:
        query += " AND admission_date >= ?"
        params.append(start_date)
    
    if end_date:
        query += " AND admission_date <= ?"
        params.append(end_date)
    
    query += " GROUP BY DATE(admission_date), department, status ORDER BY date"
    
    return db.execute_query(query, tuple(params))

