"""
Data models for Hospital Resource Optimization System
"""
import pandas as pd
from typing import List, Dict, Optional


class Patient:
    """Patient model"""
    
    def __init__(self, patient_id, name, age, priority, department, 
                 medical_condition, estimated_stay_days, status='pending'):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.priority = priority  # 1-5, 5 being highest priority
        self.department = department
        self.medical_condition = medical_condition
        self.estimated_stay_days = estimated_stay_days
        self.status = status
        self.bed_id = None
        self.or_schedule = None
    
    def to_dict(self):
        return {
            'patient_id': self.patient_id,
            'name': self.name,
            'age': self.age,
            'priority': self.priority,
            'department': self.department,
            'medical_condition': self.medical_condition,
            'estimated_stay_days': self.estimated_stay_days,
            'status': self.status
        }


class Resource:
    """Hospital resource model"""
    
    def __init__(self, resource_id, resource_type, total_capacity, 
                 allocated=0, status='available'):
        self.resource_id = resource_id
        self.resource_type = resource_type
        self.total_capacity = total_capacity
        self.allocated = allocated
        self.available = total_capacity - allocated
        self.status = status
    
    def to_dict(self):
        return {
            'resource_id': self.resource_id,
            'resource_type': self.resource_type,
            'total_capacity': self.total_capacity,
            'allocated': self.allocated,
            'available': self.available,
            'status': self.status
        }


class OptimizationResult:
    """Result of resource optimization"""
    
    def __init__(self, success: bool, allocations: List[Dict], 
                 utilization_rate: float, message: str = ""):
        self.success = success
        self.allocations = allocations
        self.utilization_rate = utilization_rate
        self.message = message
    
    def to_dict(self):
        return {
            'success': self.success,
            'allocations': self.allocations,
            'utilization_rate': round(self.utilization_rate, 2),
            'message': self.message
        }


class BedAllocationModel:
    """Model for bed allocation optimization"""
    
    def __init__(self):
        self.patients = []
        self.beds = []
        self.allocation_results = []
    
    def add_patient(self, patient: Patient):
        self.patients.append(patient)
    
    def add_bed(self, bed_data: Dict):
        self.beds.append(bed_data)
    
    def optimize(self):
        """Optimize bed allocation using greedy algorithm"""
        # Sort patients by priority
        sorted_patients = sorted(self.patients, key=lambda p: p.priority, reverse=True)
        
        # Sort beds by department and availability
        available_beds = sorted([b for b in self.beds if b['is_available']], 
                               key=lambda b: (b['department'], b['bed_id']))
        
        allocations = []
        allocated_patients = 0
        
        for patient in sorted_patients:
            # Find suitable bed in same department
            for bed in available_beds:
                if bed['department'] == patient.department:
                    allocations.append({
                        'patient_id': patient.patient_id,
                        'patient_name': patient.name,
                        'bed_id': bed['bed_id'],
                        'department': bed['department'],
                        'priority': patient.priority
                    })
                    allocated_patients += 1
                    available_beds.remove(bed)
                    break
        
        utilization = (allocated_patients / len(self.patients)) * 100 if self.patients else 0
        
        return OptimizationResult(
            success=len(allocations) > 0,
            allocations=allocations,
            utilization_rate=utilization,
            message=f"Allocated {allocated_patients} out of {len(sorted_patients)} patients"
        )


class ORSchedulingModel:
    """Model for operating room scheduling"""
    
    def __init__(self):
        self.surgeries = []
        self.operating_rooms = []
    
    def add_surgery(self, surgery_data: Dict):
        self.surgeries.append(surgery_data)
    
    def add_operating_room(self, or_data: Dict):
        self.operating_rooms.append(or_data)
    
    def optimize(self):
        """Optimize OR scheduling"""
        # Sort surgeries by priority and estimated duration
        sorted_surgeries = sorted(self.surgeries, 
                                key=lambda s: (s['priority'], s['estimated_duration']))
        
        available_ors = [or_room for or_room in self.operating_rooms if or_room['is_available']]
        
        allocations = []
        scheduled_count = 0
        current_time = 0
        
        for surgery in sorted_surgeries:
            for or_room in available_ors:
                allocations.append({
                    'surgery_id': surgery['surgery_id'],
                    'patient_name': surgery['patient_name'],
                    'room_id': or_room['room_id'],
                    'room_number': or_room['room_number'],
                    'scheduled_time': current_time,
                    'duration': surgery['estimated_duration']
                })
                scheduled_count += 1
                current_time += surgery['estimated_duration']
                break
        
        return {
            'success': len(allocations) > 0,
            'allocations': allocations,
            'scheduled': scheduled_count,
            'message': f"Scheduled {scheduled_count} surgeries"
        }

