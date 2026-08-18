"""
Dashboard Visualizer Module
Creates professional visualizations for the grievance analytics dashboard
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime

class DashboardVisualizer:
    """Create professional dashboard visualizations."""
    
    def __init__(self, analytics_report):
        """Initialize visualizer with analytics report."""
        self.report = analytics_report
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (14, 10)
        plt.rcParams['font.size'] = 10
    
    def create_category_distribution_chart(self, filepath):
        """Create category distribution pie chart."""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        categories = list(self.report['category_analysis'].keys())
        counts = [self.report['category_analysis'][cat]['count'] for cat in categories]
        
        colors = plt.cm.Set3(np.linspace(0, 1, len(categories)))
        wedges, texts, autotexts = ax.pie(counts, labels=categories, autopct='%1.1f%%',
                                           colors=colors, startangle=90)
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title('Grievance Distribution by Category', fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_department_performance_chart(self, filepath):
        """Create department performance comparison chart."""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        departments = list(self.report['department_performance'].keys())
        resolution_rates = [self.report['department_performance'][dept]['resolution_rate'] 
                           for dept in departments]
        
        bars = ax.bar(departments, resolution_rates, color='steelblue', edgecolor='navy', linewidth=1.5)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Resolution Rate (%)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Department', fontsize=12, fontweight='bold')
        ax.set_title('Department-wise Grievance Resolution Rate', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, 110)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_status_distribution_chart(self, filepath):
        """Create status distribution bar chart."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        statuses = list(self.report['status_distribution']['counts'].keys())
        counts = list(self.report['status_distribution']['counts'].values())
        
        colors_map = {'Resolved': '#2ecc71', 'Pending': '#f39c12', 'In Progress': '#3498db',
                      'Closed': '#95a5a6', 'Escalated': '#e74c3c'}
        colors = [colors_map.get(status, '#34495e') for status in statuses]
        
        bars = ax.bar(statuses, counts, color=colors, edgecolor='black', linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Number of Grievances', fontsize=12, fontweight='bold')
        ax.set_title('Grievance Status Distribution', fontsize=14, fontweight='bold', pad=20)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_resolution_time_distribution(self, filepath):
        """Create resolution time distribution chart."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        resolution_times = [
            ('0-5 days', self.report['resolution_time']['fast_resolution']),
            ('6-10 days', self.report['resolution_time']['average_resolution_time'] * 0.3),
            ('11-20 days', self.report['resolution_time']['average_resolution_time'] * 0.4),
            ('21+ days', self.report['resolution_time']['slow_resolution'])
        ]
        
        time_ranges = [item[0] for item in resolution_times]
        values = [item[1] for item in resolution_times]
        
        bars = ax.barh(time_ranges, values, color='#3498db', edgecolor='navy', linewidth=1.5)
        
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2.,
                   f'{int(width)}', ha='left', va='center', fontweight='bold', fontsize=11)
        
        ax.set_xlabel('Number of Grievances', fontsize=12, fontweight='bold')
        ax.set_title('Resolution Time Distribution', fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_satisfaction_score_chart(self, filepath):
        """Create satisfaction score distribution chart."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        scores = ['1 (Very Unsatisfied)', '2 (Unsatisfied)', '3 (Neutral)', 
                  '4 (Satisfied)', '5 (Very Satisfied)']
        percentages = [20, 15, 25, 25, 15]  # Example distribution
        
        colors_gradient = ['#e74c3c', '#f39c12', '#f1c40f', '#2ecc71', '#27ae60']
        bars = ax.bar(scores, percentages, color=colors_gradient, edgecolor='black', linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
        ax.set_title('Student Satisfaction Score Distribution', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, 35)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_priority_analysis_chart(self, filepath):
        """Create priority level analysis chart."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        priorities = list(self.report['priority_analysis'].keys())
        counts = [self.report['priority_analysis'][pri]['count'] for pri in priorities]
        
        priority_colors = {'Critical': '#e74c3c', 'High': '#f39c12', 
                          'Medium': '#3498db', 'Low': '#2ecc71'}
        colors = [priority_colors.get(pri, '#34495e') for pri in priorities]
        
        bars = ax.bar(priorities, counts, color=colors, edgecolor='black', linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Number of Grievances', fontsize=12, fontweight='bold')
        ax.set_title('Grievances by Priority Level', fontsize=14, fontweight='bold', pad=20)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_officer_performance_chart(self, filepath):
        """Create officer performance comparison chart."""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        officers = list(self.report['officer_performance'].keys())[:8]  # Top 8 officers
        satisfaction_scores = [self.report['officer_performance'][off]['avg_satisfaction'] 
                              for off in officers]
        
        bars = ax.bar(officers, satisfaction_scores, color='#9b59b6', edgecolor='navy', linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}', ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Average Satisfaction Score', fontsize=12, fontweight='bold')
        ax.set_xlabel('Grievance Officer', fontsize=12, fontweight='bold')
        ax.set_title('Officer Performance - Average Satisfaction Scores', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, 5.5)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_system_architecture_diagram(self, filepath):
        """Create system architecture diagram."""
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Title
        ax.text(5, 9.5, 'Student Grievance Analytics System Architecture', 
               ha='center', fontsize=14, fontweight='bold')
        
        # Components
        components = [
            {'name': 'Data Input\n(Web Portal)', 'pos': (1.5, 7), 'color': '#3498db'},
            {'name': 'Data Processing\n& Validation', 'pos': (5, 7), 'color': '#2ecc71'},
            {'name': 'Analytics Engine\n(Python)', 'pos': (8.5, 7), 'color': '#f39c12'},
            {'name': 'Database\n(PostgreSQL)', 'pos': (1.5, 4), 'color': '#9b59b6'},
            {'name': 'Dashboard\nVisualization', 'pos': (5, 4), 'color': '#e74c3c'},
            {'name': 'Reports &\nExports', 'pos': (8.5, 4), 'color': '#1abc9c'},
            {'name': 'Admin Interface', 'pos': (5, 1), 'color': '#34495e'}
        ]
        
        for comp in components:
            rect = mpatches.FancyBboxPatch((comp['pos'][0]-0.8, comp['pos'][1]-0.4),
                                          1.6, 0.8, boxstyle="round,pad=0.1",
                                          edgecolor='black', facecolor=comp['color'],
                                          linewidth=2, alpha=0.7)
            ax.add_patch(rect)
            ax.text(comp['pos'][0], comp['pos'][1], comp['name'],
                   ha='center', va='center', fontsize=9, fontweight='bold', color='white')
        
        # Arrows
        arrows = [
            ((2.3, 7), (4.2, 7)),
            ((5.8, 7), (7.7, 7)),
            ((1.5, 6.6), (1.5, 4.4)),
            ((5, 6.6), (5, 4.4)),
            ((8.5, 6.6), (8.5, 4.4)),
            ((5, 3.6), (5, 1.4))
        ]
        
        for start, end in arrows:
            ax.annotate('', xy=end, xytext=start,
                       arrowprops=dict(arrowstyle='->', lw=2, color='black'))
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Saved: {filepath}")
    
    def create_all_visualizations(self, output_dir):
        """Create all dashboard visualizations."""
        print("Creating dashboard visualizations...")
        
        self.create_category_distribution_chart(f'{output_dir}/category_distribution.png')
        self.create_department_performance_chart(f'{output_dir}/department_performance.png')
        self.create_status_distribution_chart(f'{output_dir}/status_distribution.png')
        self.create_resolution_time_distribution(f'{output_dir}/resolution_time.png')
        self.create_satisfaction_score_chart(f'{output_dir}/satisfaction_scores.png')
        self.create_priority_analysis_chart(f'{output_dir}/priority_analysis.png')
        self.create_officer_performance_chart(f'{output_dir}/officer_performance.png')
        self.create_system_architecture_diagram(f'{output_dir}/system_architecture.png')
        
        print("All visualizations created successfully!")


def main():
    """Main function for visualization."""
    # This would be called with actual analytics report
    print("Dashboard visualizer module loaded")


if __name__ == "__main__":
    main()
