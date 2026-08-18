"""
Main Application Module
Orchestrates the grievance analytics system
"""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from grievance_data_generator import GrievanceDataGenerator
from grievance_analytics import GrievanceAnalytics
from dashboard_visualizer import DashboardVisualizer


class GrievanceAnalyticsApplication:
    """Main application for grievance analytics."""
    
    def __init__(self, data_dir, results_dir):
        """Initialize the application."""
        self.data_dir = data_dir
        self.results_dir = results_dir
        Path(self.results_dir).mkdir(parents=True, exist_ok=True)
    
    def run_full_pipeline(self, num_records=500):
        """Run the complete analytics pipeline."""
        print("=" * 60)
        print("STUDENT GRIEVANCE ANALYTICS SYSTEM")
        print("=" * 60)
        
        # Step 1: Generate Data
        print("\n[Step 1] Generating Grievance Data...")
        generator = GrievanceDataGenerator(num_records=num_records)
        df = generator.generate_grievance_data()
        stats = generator.generate_statistics(df)
        
        csv_path = f'{self.data_dir}/grievances.csv'
        json_path = f'{self.data_dir}/grievance_stats.json'
        
        generator.save_to_csv(df, csv_path)
        generator.save_to_json(stats, json_path)
        
        print(f"✓ Generated {num_records} grievance records")
        print(f"✓ Data saved to {csv_path}")
        
        # Step 2: Perform Analytics
        print("\n[Step 2] Performing Analytics...")
        analytics = GrievanceAnalytics(df)
        report = analytics.generate_comprehensive_report()
        
        report_path = f'{self.results_dir}/analytics_report.json'
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"✓ Analytics completed")
        print(f"✓ Report saved to {report_path}")
        
        # Step 3: Create Visualizations
        print("\n[Step 3] Creating Dashboard Visualizations...")
        visualizer = DashboardVisualizer(report)
        visualizer.create_all_visualizations(self.results_dir)
        
        print(f"✓ Visualizations saved to {self.results_dir}")
        
        # Step 4: Print Summary
        self.print_summary(report)
        
        return report, df
    
    def print_summary(self, report):
        """Print analytics summary."""
        print("\n" + "=" * 60)
        print("ANALYTICS SUMMARY")
        print("=" * 60)
        
        print(f"\nTotal Grievances: {report['total_records']}")
        
        print("\n--- Status Distribution ---")
        for status, count in report['status_distribution']['counts'].items():
            percentage = report['status_distribution']['percentages'][status]
            print(f"  {status}: {count} ({percentage:.1f}%)")
        
        print("\n--- Top Grievance Categories ---")
        sorted_categories = sorted(
            report['category_analysis'].items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        for i, (category, data) in enumerate(sorted_categories[:5], 1):
            print(f"  {i}. {category}: {data['count']} ({data['percentage']:.1f}%)")
        
        print("\n--- Resolution Metrics ---")
        print(f"  Average Resolution Time: {report['resolution_time']['average_resolution_time']:.1f} days")
        print(f"  Median Resolution Time: {report['resolution_time']['median_resolution_time']:.1f} days")
        print(f"  Fast Resolutions (≤5 days): {report['resolution_time']['fast_resolution']}")
        print(f"  Slow Resolutions (>20 days): {report['resolution_time']['slow_resolution']}")
        
        print("\n--- Satisfaction Metrics ---")
        print(f"  Average Satisfaction Score: {report['satisfaction_analysis']['average_satisfaction']:.2f}/5")
        print(f"  Satisfaction Rate (≥4 stars): {report['satisfaction_analysis']['satisfaction_rate']:.1f}%")
        
        print("\n--- Department Performance (Top 3) ---")
        sorted_depts = sorted(
            report['department_performance'].items(),
            key=lambda x: x[1]['resolution_rate'],
            reverse=True
        )
        for i, (dept, data) in enumerate(sorted_depts[:3], 1):
            print(f"  {i}. {dept}:")
            print(f"     Total: {data['total_grievances']}, Resolved: {data['resolved']}")
            print(f"     Resolution Rate: {data['resolution_rate']:.1f}%")
        
        print("\n" + "=" * 60)


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Student Grievance Analytics System')
    parser.add_argument('--records', type=int, default=500, help='Number of grievance records to generate')
    parser.add_argument('--data-dir', default='/home/ubuntu/grievance_analytics_system/data',
                       help='Data directory')
    parser.add_argument('--results-dir', default='/home/ubuntu/grievance_analytics_system/results',
                       help='Results directory')
    
    args = parser.parse_args()
    
    app = GrievanceAnalyticsApplication(args.data_dir, args.results_dir)
    report, df = app.run_full_pipeline(num_records=args.records)
    
    print("\n✓ Pipeline completed successfully!")
    print(f"✓ Results saved to: {args.results_dir}")


if __name__ == "__main__":
    main()
