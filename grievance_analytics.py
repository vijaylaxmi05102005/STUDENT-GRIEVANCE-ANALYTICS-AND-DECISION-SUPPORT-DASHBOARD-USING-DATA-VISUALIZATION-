"""
Grievance Analytics Module
Performs advanced analytics on student grievance data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import Counter

class GrievanceAnalytics:
    """Perform analytics on grievance data."""
    
    def __init__(self, dataframe):
        """Initialize analytics with grievance data."""
        self.df = dataframe
        self.df['Date_Filed'] = pd.to_datetime(self.df['Date_Filed'])
        self.df['Date_Resolved'] = pd.to_datetime(self.df['Date_Resolved'])
    
    def get_trend_analysis(self):
        """Analyze grievance trends over time."""
        monthly_data = self.df.groupby(self.df['Date_Filed'].dt.to_period('M')).size()
        
        # Convert Period keys to strings for JSON serialization
        monthly_counts_str = {str(k): v for k, v in monthly_data.to_dict().items()}
        
        trend = {
            'monthly_counts': monthly_counts_str,
            'total_trend': monthly_data.tolist(),
            'average_monthly': float(monthly_data.mean()),
            'peak_month': str(monthly_data.idxmax()),
            'lowest_month': str(monthly_data.idxmin())
        }
        return trend
    
    def get_category_analysis(self):
        """Analyze grievances by category."""
        category_stats = {}
        for category in self.df['Category'].unique():
            cat_data = self.df[self.df['Category'] == category]
            category_stats[category] = {
                'count': len(cat_data),
                'percentage': (len(cat_data) / len(self.df)) * 100,
                'avg_resolution_time': cat_data['Resolution_Days'].mean(),
                'avg_satisfaction': cat_data['Satisfaction_Score'].mean(),
                'resolved_count': len(cat_data[cat_data['Status'] == 'Resolved'])
            }
        return category_stats
    
    def get_department_performance(self):
        """Analyze department-wise grievance performance."""
        dept_stats = {}
        for dept in self.df['Department'].unique():
            dept_data = self.df[self.df['Department'] == dept]
            dept_stats[dept] = {
                'total_grievances': len(dept_data),
                'resolved': len(dept_data[dept_data['Status'] == 'Resolved']),
                'pending': len(dept_data[dept_data['Status'] == 'Pending']),
                'resolution_rate': (len(dept_data[dept_data['Status'] == 'Resolved']) / len(dept_data)) * 100,
                'avg_resolution_time': dept_data['Resolution_Days'].mean(),
                'avg_satisfaction': dept_data['Satisfaction_Score'].mean()
            }
        return dept_stats
    
    def get_resolution_time_analysis(self):
        """Analyze resolution time patterns."""
        resolution_stats = {
            'average_resolution_time': self.df['Resolution_Days'].mean(),
            'median_resolution_time': self.df['Resolution_Days'].median(),
            'min_resolution_time': self.df['Resolution_Days'].min(),
            'max_resolution_time': self.df['Resolution_Days'].max(),
            'std_dev': self.df['Resolution_Days'].std(),
            'fast_resolution': len(self.df[self.df['Resolution_Days'] <= 5]),
            'slow_resolution': len(self.df[self.df['Resolution_Days'] > 20])
        }
        return resolution_stats
    
    def get_priority_analysis(self):
        """Analyze grievances by priority level."""
        priority_stats = {}
        for priority in self.df['Priority'].unique():
            pri_data = self.df[self.df['Priority'] == priority]
            priority_stats[priority] = {
                'count': len(pri_data),
                'percentage': (len(pri_data) / len(self.df)) * 100,
                'avg_resolution_time': pri_data['Resolution_Days'].mean(),
                'resolved_rate': (len(pri_data[pri_data['Status'] == 'Resolved']) / len(pri_data)) * 100
            }
        return priority_stats
    
    def get_satisfaction_analysis(self):
        """Analyze satisfaction scores."""
        satisfaction_stats = {
            'average_satisfaction': self.df['Satisfaction_Score'].mean(),
            'median_satisfaction': self.df['Satisfaction_Score'].median(),
            'satisfied_count': len(self.df[self.df['Satisfaction_Score'] >= 4]),
            'dissatisfied_count': len(self.df[self.df['Satisfaction_Score'] <= 2]),
            'satisfaction_rate': (len(self.df[self.df['Satisfaction_Score'] >= 4]) / len(self.df)) * 100
        }
        return satisfaction_stats
    
    def get_recurring_issues(self, top_n=10):
        """Identify recurring issues."""
        issue_counts = self.df['Description'].value_counts().head(top_n)
        recurring = {
            'issue': issue_counts.index.tolist(),
            'count': issue_counts.values.tolist()
        }
        return recurring
    
    def get_officer_performance(self):
        """Analyze officer performance metrics."""
        officer_stats = {}
        for officer in self.df['Assigned_Officer'].unique():
            off_data = self.df[self.df['Assigned_Officer'] == officer]
            officer_stats[officer] = {
                'total_assigned': len(off_data),
                'resolved': len(off_data[off_data['Status'] == 'Resolved']),
                'resolution_rate': (len(off_data[off_data['Status'] == 'Resolved']) / len(off_data)) * 100,
                'avg_resolution_time': off_data['Resolution_Days'].mean(),
                'avg_satisfaction': off_data['Satisfaction_Score'].mean()
            }
        return officer_stats
    
    def get_status_distribution(self):
        """Get distribution of grievance statuses."""
        status_dist = self.df['Status'].value_counts().to_dict()
        status_percentages = {}
        for status, count in status_dist.items():
            status_percentages[status] = (count / len(self.df)) * 100
        return {
            'counts': status_dist,
            'percentages': status_percentages
        }
    
    def generate_comprehensive_report(self):
        """Generate a comprehensive analytics report."""
        report = {
            'timestamp': datetime.now().isoformat(),
            'total_records': len(self.df),
            'trend_analysis': self.get_trend_analysis(),
            'category_analysis': self.get_category_analysis(),
            'department_performance': self.get_department_performance(),
            'resolution_time': self.get_resolution_time_analysis(),
            'priority_analysis': self.get_priority_analysis(),
            'satisfaction_analysis': self.get_satisfaction_analysis(),
            'recurring_issues': self.get_recurring_issues(),
            'officer_performance': self.get_officer_performance(),
            'status_distribution': self.get_status_distribution()
        }
        return report


def main():
    """Main function for analytics."""
    # Load data
    df = pd.read_csv('/home/ubuntu/grievance_analytics_system/data/grievances.csv')
    
    # Perform analytics
    analytics = GrievanceAnalytics(df)
    report = analytics.generate_comprehensive_report()
    
    # Print summary
    print("\n=== Grievance Analytics Report ===")
    print(f"Total Grievances: {report['total_records']}")
    print(f"\nTrend Analysis:")
    print(f"  Average Monthly: {report['trend_analysis']['average_monthly']:.1f}")
    print(f"  Peak Month: {report['trend_analysis']['peak_month']}")
    
    print(f"\nResolution Time:")
    print(f"  Average: {report['resolution_time']['average_resolution_time']:.1f} days")
    print(f"  Median: {report['resolution_time']['median_resolution_time']:.1f} days")
    
    print(f"\nSatisfaction:")
    print(f"  Average Score: {report['satisfaction_analysis']['average_satisfaction']:.2f}/5")
    print(f"  Satisfaction Rate: {report['satisfaction_analysis']['satisfaction_rate']:.1f}%")
    
    return report


if __name__ == "__main__":
    main()
