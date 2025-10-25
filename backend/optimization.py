"""
AI-powered optimization algorithms for hospital resource allocation
Uses linear programming (PULP) and constraint optimization (OR-Tools)
"""
import numpy as np
import pandas as pd
from pulp import LpMaximize, LpProblem, LpVariable, lpSum, LpStatus
from typing import List, Dict
import json
from backend.models import OptimizationResult


class ResourceOptimizer:
    """AI-powered resource optimization using linear programming"""
    
    def __init__(self):
        self.problem = None
        self.variables = {}
    
    def optimize_bed_allocation(self, patients: List[Dict], beds: List[Dict]) -> Dict:
        """
        Optimize bed allocation using linear programming
        Objective: Maximize priority-weighted patient allocation
        Constraints:
        - Each patient gets at most one bed
        - Each bed can accommodate at most one patient
        - Department matching constraints
        """
        # Create problem
        prob = LpProblem("Bed_Allocation", LpMaximize)
        
        # Create variables: x[i][j] = 1 if patient i gets bed j
        x = {}
        for patient in patients:
            pid = patient['patient_id']
            for bed in beds:
                if bed['department'] == patient['department'] and bed['is_available']:
                    x[(pid, bed['bed_id'])] = LpVariable(f"x_{pid}_{bed['bed_id']}", cat='Binary')
        
        # Objective: Maximize priority-weighted allocation
        prob += lpSum([patient['priority'] * x.get((patient['patient_id'], bed['bed_id']), 0)
                      for patient in patients
                      for bed in beds
                      if bed['department'] == patient['department'] and bed['is_available']])
        
        # Constraints: Each patient gets at most one bed
        for patient in patients:
            prob += lpSum([x.get((patient['patient_id'], bed['bed_id']), 0)
                          for bed in beds
                          if bed['department'] == patient['department'] and bed['is_available']]) <= 1
        
        # Constraints: Each bed gets at most one patient
        for bed in beds:
            if bed['is_available']:
                prob += lpSum([x.get((patient['patient_id'], bed['bed_id']), 0)
                              for patient in patients
                              if patient['department'] == bed['department']]) <= 1
        
        # Solve
        prob.solve()
        
        # Extract results
        allocations = []
        if LpStatus[prob.status] == 'Optimal':
            for patient in patients:
                pid = patient['patient_id']
                for bed in beds:
                    if bed['is_available'] and (pid, bed['bed_id']) in x:
                        if x[(pid, bed['bed_id'])].value() == 1:
                            allocations.append({
                                'patient_id': pid,
                                'patient_name': patient['name'],
                                'bed_id': bed['bed_id'],
                                'bed_number': bed['bed_number'],
                                'department': bed['department'],
                                'priority': patient['priority']
                            })
                            break
        
        utilization = (len(allocations) / len(patients) * 100) if patients else 0
        
        return {
            'success': len(allocations) > 0,
            'allocations': allocations,
            'utilization_rate': round(utilization, 2),
            'message': f"Optimized allocation: {len(allocations)}/{len(patients)} patients assigned"
        }
    
    def optimize_operating_rooms(self, surgeries: List[Dict], operating_rooms: List[Dict]) -> Dict:
        """
        Optimize operating room scheduling using greedy algorithm with priority
        """
        # Sort surgeries by priority and estimated duration
        sorted_surgeries = sorted(surgeries, 
                                key=lambda s: (-s['priority'], s['estimated_duration']))
        
        available_ors = sorted([or_room for or_room in operating_rooms if or_room['is_available']],
                              key=lambda r: r['room_number'])
        
        allocations = []
        room_times = {or_room['room_id']: 0 for or_room in available_ors}
        
        for surgery in sorted_surgeries:
            # Find earliest available OR
            best_room = None
            earliest_time = float('inf')
            
            for or_room in available_ors:
                if room_times[or_room['room_id']] < earliest_time:
                    earliest_time = room_times[or_room['room_id']]
                    best_room = or_room
            
            if best_room:
                allocations.append({
                    'surgery_id': surgery['surgery_id'],
                    'patient_name': surgery['patient_name'],
                    'procedure': surgery['procedure'],
                    'room_id': best_room['room_id'],
                    'room_number': best_room['room_number'],
                    'scheduled_time': room_times[best_room['room_id']],
                    'duration': surgery['estimated_duration'],
                    'priority': surgery['priority']
                })
                room_times[best_room['room_id']] += surgery['estimated_duration']
        
        total_duration = max(room_times.values()) if room_times.values() else 0
        
        return {
            'success': len(allocations) > 0,
            'allocations': allocations,
            'utilization_rate': round((len(allocations) / len(surgeries) * 100) if surgeries else 0, 2),
            'total_duration': total_duration,
            'message': f"Scheduled {len(allocations)} surgeries across {len(available_ors)} rooms"
        }
    
    def optimize_staff_assignment(self, staff: List[Dict], shifts: List[Dict]) -> Dict:
        """
        Optimize staff assignment using constraint satisfaction
        """
        # Simple greedy assignment based on skills and availability
        assignments = []
        available_staff = {s['staff_id']: s for s in staff}
        
        for shift in shifts:
            # Find best matching staff member
            for staff_id, staff_member in available_staff.items():
                if all(skill in staff_member['skills'] for skill in shift['required_skills']):
                    assignments.append({
                        'shift_id': shift['shift_id'],
                        'staff_id': staff_id,
                        'staff_name': staff_member['name'],
                        'role': staff_member['role'],
                        'shift_type': shift['type'],
                        'duration': shift['duration']
                    })
                    break
        
        return {
            'success': len(assignments) > 0,
            'assignments': assignments,
            'utilization_rate': round((len(assignments) / len(shifts) * 100) if shifts else 0, 2),
            'message': f"Assigned {len(assignments)} staff members to shifts"
        }


def calculate_utilization_metrics(resources: List[Dict]) -> Dict:
    """Calculate utilization metrics for analytics"""
    if not resources:
        return {}
    
    df = pd.DataFrame(resources)
    
    metrics = {
        'total_resources': len(resources),
        'total_capacity': int(df['total_capacity'].sum()),
        'allocated': int(df['allocated'].sum()),
        'utilization_rate': round((df['allocated'].sum() / df['total_capacity'].sum() * 100), 2) 
                           if df['total_capacity'].sum() > 0 else 0,
        'by_type': {}
    }
    
    # Calculate by resource type
    for resource_type in df['resource_type'].unique():
        type_df = df[df['resource_type'] == resource_type]
        metrics['by_type'][resource_type] = {
            'total_capacity': int(type_df['total_capacity'].sum()),
            'allocated': int(type_df['allocated'].sum()),
            'utilization_rate': round((type_df['allocated'].sum() / type_df['total_capacity'].sum() * 100), 2)
                              if type_df['total_capacity'].sum() > 0 else 0
        }
    
    return metrics


def predict_demand(data: pd.DataFrame, days_ahead: int = 7) -> Dict:
    """Predict future demand using historical data"""
    from sklearn.linear_model import LinearRegression
    
    # Prepare data
    df = data.copy()
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    
    # Simple linear regression for prediction
    model = LinearRegression()
    X = np.array(range(len(df))).reshape(-1, 1)
    y = df['patient_count'].values
    
    model.fit(X, y)
    
    # Predict future
    future_days = np.array(range(len(df), len(df) + days_ahead)).reshape(-1, 1)
    predictions = model.predict(future_days)
    
    return {
        'predictions': [max(0, int(p)) for p in predictions],
        'trend': 'increasing' if predictions[-1] > predictions[0] else 'decreasing',
        'average_demand': round(np.mean(predictions), 1)
    }

