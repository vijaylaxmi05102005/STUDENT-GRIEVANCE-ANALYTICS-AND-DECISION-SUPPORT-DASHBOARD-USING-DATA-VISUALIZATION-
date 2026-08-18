"""
Grievance Data Generator Module
Generates realistic student grievance data for analytics and testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json

class GrievanceDataGenerator:
    """Generate synthetic student grievance data for analytics."""
    
    def __init__(self, num_records=500):
        """Initialize the data generator."""
        self.num_records = num_records
        self.grievance_categories = [
            'Academic', 'Hostel', 'Examination', 'Transportation',
            'Campus Services', 'Facilities', 'Faculty', 'Administration'
        ]
        self.departments = [
            'Engineering', 'Science', 'Commerce', 'Arts',
            'Management', 'Law', 'Medicine', 'Architecture'
        ]
        self.statuses = ['Resolved', 'Pending', 'In Progress', 'Closed', 'Escalated']
        self.priorities = ['Low', 'Medium', 'High', 'Critical']
        
    def generate_grievance_data(self):
        """Generate synthetic grievance data."""
        data = []
        base_date = datetime.now() - timedelta(days=365)
        
        for i in range(self.num_records):
            grievance_date = base_date + timedelta(days=random.randint(0, 365))
            resolution_date = grievance_date + timedelta(days=random.randint(1, 30))
            
            record = {
                'Grievance_ID': f'GRV{i+1:05d}',
                'Student_ID': f'STU{random.randint(1000, 9999)}',
                'Category': random.choice(self.grievance_categories),
                'Department': random.choice(self.departments),
                'Date_Filed': grievance_date.strftime('%Y-%m-%d'),
                'Date_Resolved': resolution_date.strftime('%Y-%m-%d'),
                'Status': random.choice(self.statuses),
                'Priority': random.choice(self.priorities),
                'Resolution_Days': random.randint(1, 30),
                'Satisfaction_Score': random.randint(1, 5),
                'Description': self._generate_description(),
                'Assigned_Officer': f'Officer_{random.randint(1, 10)}'
            }
            data.append(record)
        
        return pd.DataFrame(data)
    
    def _generate_description(self):
        """Generate a sample grievance description."""
        descriptions = [
            'Issue with course materials and curriculum',
            'Hostel accommodation problems',
            'Examination schedule conflicts',
            'Transportation service delays',
            'Library facility issues',
            'Canteen service complaints',
            'Internet connectivity problems',
            'Administrative process delays',
            'Faculty attendance concerns',
            'Campus safety issues'
        ]
        return random.choice(descriptions)
    
    def generate_statistics(self, df):
        """Generate summary statistics from grievance data."""
        stats = {
            'total_grievances': len(df),
            'resolved_count': len(df[df['Status'] == 'Resolved']),
            'pending_count': len(df[df['Status'] == 'Pending']),
            'average_resolution_time': df['Resolution_Days'].mean(),
            'average_satisfaction': df['Satisfaction_Score'].mean(),
            'category_distribution': df['Category'].value_counts().to_dict(),
            'department_distribution': df['Department'].value_counts().to_dict(),
            'status_distribution': df['Status'].value_counts().to_dict(),
            'priority_distribution': df['Priority'].value_counts().to_dict()
        }
        return stats
    
    def save_to_csv(self, df, filepath):
        """Save grievance data to CSV file."""
        df.to_csv(filepath, index=False)
        print(f"Data saved to {filepath}")
        return filepath
    
    def save_to_json(self, data, filepath):
        """Save data to JSON file."""
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        print(f"Data saved to {filepath}")
        return filepath


def main():
    """Main function to generate and save grievance data."""
    generator = GrievanceDataGenerator(num_records=500)
    
    # Generate data
    print("Generating grievance data...")
    df = generator.generate_grievance_data()
    
    # Generate statistics
    print("Calculating statistics...")
    stats = generator.generate_statistics(df)
    
    # Save data
    csv_path = '/home/ubuntu/grievance_analytics_system/data/grievances.csv'
    json_path = '/home/ubuntu/grievance_analytics_system/data/grievance_stats.json'
    
    generator.save_to_csv(df, csv_path)
    generator.save_to_json(stats, json_path)
    
    # Print summary
    print("\n=== Grievance Data Summary ===")
    print(f"Total Grievances: {stats['total_grievances']}")
    print(f"Resolved: {stats['resolved_count']}")
    print(f"Pending: {stats['pending_count']}")
    print(f"Average Resolution Time: {stats['average_resolution_time']:.1f} days")
    print(f"Average Satisfaction Score: {stats['average_satisfaction']:.2f}/5")
    
    return df, stats


if __name__ == "__main__":
    main()
