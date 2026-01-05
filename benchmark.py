# benchmark.py
import sys
import tracemalloc
import matplotlib.pyplot as plt
import csv
import pandas as pd
from utils import Stopwatch

class AlgorithmBenchmark:
    """A class to benchmark sorting algorithms and visualize results."""

    def __init__(self, num_runs=5):
        self.num_runs = num_runs  # Number of times to run each test
        self.results = {
            'algorithm_names': [],
            'dataset_sizes': [],
            'run_number': [],
            'execution_times': [],
            'memory_usage': []
        }

    def benchmark_algorithm(self, sorting_function, dataset, algorithm_name, dataset_size, run_number):
        """
        Benchmark a single sorting algorithm on a dataset.

        Args:
            sorting_function: The sorting function to test
            dataset: The list/array to sort
            algorithm_name: Name of the algorithm (e.g., "BST Sort")
            dataset_size: Size of the dataset
            run_number: Which run this is (1-5)

        Returns:
            dict: Contains execution_time and memory_used
        """
        # Make a copy to avoid modifying original
        data_copy = dataset.copy()

        # Start memory tracking
        tracemalloc.start()

        # Start time tracking
        stopwatch = Stopwatch(verbose=False)
        stopwatch.start()

        # Run the sorting algorithm
        sorting_function(data_copy)

        # End time tracking
        execution_time = stopwatch.end()

        # Get memory usage (in MB)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        memory_used = peak / (1024 * 1024)  # Convert to MB

        # Store results
        self.results['algorithm_names'].append(algorithm_name)
        self.results['dataset_sizes'].append(dataset_size)
        self.results['run_number'].append(run_number)
        self.results['execution_times'].append(execution_time)
        self.results['memory_usage'].append(memory_used)

        print(f"{algorithm_name} | Size: {dataset_size} | Run {run_number}/{self.num_runs} | Time: {execution_time:.6f}s | Memory: {memory_used:.4f}MB")

        return {
            'execution_time': execution_time,
            'memory_used': memory_used
        }

    def run_full_benchmark(self, algorithms_dict, datasets_list):
        """
        Run benchmarks on multiple algorithms across multiple datasets.
        Runs each test multiple times for statistical validity.

        Args:
            algorithms_dict: Dict of {"Algorithm Name": sorting_function}
            datasets_list: List of datasets from DataSetGenerator
        """
        for algo_name, algo_func in algorithms_dict.items():
            for dataset in datasets_list:
                # Run each test multiple times
                for run in range(1, self.num_runs + 1):
                    self.benchmark_algorithm(
                        algo_func,
                        dataset,
                        algo_name,
                        len(dataset),
                        run
                    )

    def save_to_csv(self, filename='output/benchmark_results.csv'):
        """Save results to CSV file for SPSS import."""
        # Create DataFrame
        df = pd.DataFrame(self.results)

        # Save to CSV
        df.to_csv(filename, index=False)
        print(f"\nResults saved to {filename}")
        return df

    def save_summary_statistics(self, filename='output/summary_statistics.csv'):
        """Calculate and save summary statistics (mean, std, min, max) for SPSS."""
        df = pd.DataFrame(self.results)

        # Group by algorithm and dataset size, calculate statistics
        summary = df.groupby(['algorithm_names', 'dataset_sizes']).agg({
            'execution_times': ['mean', 'std', 'min', 'max', 'count'],
            'memory_usage': ['mean', 'std', 'min', 'max']
        }).reset_index()

        # Flatten column names
        summary.columns = ['Algorithm', 'Dataset_Size',
                          'Time_Mean', 'Time_StdDev', 'Time_Min', 'Time_Max', 'Time_Count',
                          'Memory_Mean', 'Memory_StdDev', 'Memory_Min', 'Memory_Max']

        # Save to CSV
        summary.to_csv(filename, index=False)
        print(f"Summary statistics saved to {filename}")
        return summary

    def save_spss_format(self, filename='output/spss_data.csv'):
        """
        Save data in format optimized for SPSS analysis.
        Each row is one observation with all variables.
        """
        df = pd.DataFrame(self.results)

        # Rename columns to SPSS-friendly names (no spaces, short)
        df_spss = df.rename(columns={
            'algorithm_names': 'Algorithm',
            'dataset_sizes': 'DatasetSize',
            'run_number': 'Run',
            'execution_times': 'ExecutionTime',
            'memory_usage': 'MemoryUsage'
        })

        # Save
        df_spss.to_csv(filename, index=False)
        print(f"SPSS-formatted data saved to {filename}")
        return df_spss

    def print_summary_table(self):
        """Print a summary table to console."""
        df = pd.DataFrame(self.results)
        summary = df.groupby(['algorithm_names', 'dataset_sizes']).agg({
            'execution_times': ['mean', 'std'],
            'memory_usage': ['mean', 'std']
        }).reset_index()

        print("\n" + "="*80)
        print("SUMMARY STATISTICS")
        print("="*80)
        print(summary.to_string(index=False))
        print("="*80)

    def plot_time_complexity(self, save_path=None):
        """Create a line plot showing time complexity comparison using mean values."""
        df = pd.DataFrame(self.results)

        # Calculate mean for each algorithm and dataset size
        summary = df.groupby(['algorithm_names', 'dataset_sizes'])['execution_times'].mean().reset_index()

        # Organize data by algorithm
        algo_data = {}
        for _, row in summary.iterrows():
            algo_name = row['algorithm_names']
            if algo_name not in algo_data:
                algo_data[algo_name] = {'sizes': [], 'times': []}
            algo_data[algo_name]['sizes'].append(row['dataset_sizes'])
            algo_data[algo_name]['times'].append(row['execution_times'])

        # Create plot
        plt.figure(figsize=(12, 7))
        for algo_name, data in algo_data.items():
            plt.plot(data['sizes'], data['times'], marker='o', linewidth=2, markersize=8, label=algo_name)

        plt.xlabel('Dataset Size (n)', fontsize=12)
        plt.ylabel('Execution Time (seconds)', fontsize=12)
        plt.title('Time Complexity Comparison of Sorting Algorithms (Mean of 5 Runs)', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()

    def plot_space_complexity(self, save_path=None):
        """Create a line plot showing space complexity comparison using mean values."""
        df = pd.DataFrame(self.results)

        # Calculate mean for each algorithm and dataset size
        summary = df.groupby(['algorithm_names', 'dataset_sizes'])['memory_usage'].mean().reset_index()

        # Organize data by algorithm
        algo_data = {}
        for _, row in summary.iterrows():
            algo_name = row['algorithm_names']
            if algo_name not in algo_data:
                algo_data[algo_name] = {'sizes': [], 'memory': []}
            algo_data[algo_name]['sizes'].append(row['dataset_sizes'])
            algo_data[algo_name]['memory'].append(row['memory_usage'])

        # Create plot
        plt.figure(figsize=(12, 7))
        for algo_name, data in algo_data.items():
            plt.plot(data['sizes'], data['memory'], marker='s', linewidth=2, markersize=8, label=algo_name)

        plt.xlabel('Dataset Size (n)', fontsize=12)
        plt.ylabel('Memory Usage (MB)', fontsize=12)
        plt.title('Space Complexity Comparison of Sorting Algorithms (Mean of 5 Runs)', fontsize=14, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()

    def plot_four_dataset_comparison(self, save_path=None):
        """Create separate time and space plots showing all 4 dataset sizes clearly."""
        df = pd.DataFrame(self.results)

        # Calculate means
        summary = df.groupby(['algorithm_names', 'dataset_sizes']).agg({
            'execution_times': 'mean',
            'memory_usage': 'mean'
        }).reset_index()

        # Organize data
        algo_data = {}
        for _, row in summary.iterrows():
            algo_name = row['algorithm_names']
            if algo_name not in algo_data:
                algo_data[algo_name] = {'sizes': [], 'times': [], 'memory': []}
            algo_data[algo_name]['sizes'].append(row['dataset_sizes'])
            algo_data[algo_name]['times'].append(row['execution_times'])
            algo_data[algo_name]['memory'].append(row['memory_usage'])

        # Create side-by-side plots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))
        fig.suptitle('Performance Comparison Across 4 Dataset Sizes (Mean of 5 Runs)', fontsize=16, fontweight='bold')

        # Time complexity plot
        for algo_name, data in algo_data.items():
            ax1.plot(data['sizes'], data['times'], marker='o', linewidth=2, markersize=10, label=algo_name)
        ax1.set_xlabel('Dataset Size (n)', fontsize=12)
        ax1.set_ylabel('Execution Time (seconds)', fontsize=12)
        ax1.set_title('Time Complexity', fontsize=13, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)

        # Space complexity plot
        for algo_name, data in algo_data.items():
            ax2.plot(data['sizes'], data['memory'], marker='s', linewidth=2, markersize=10, label=algo_name)
        ax2.set_xlabel('Dataset Size (n)', fontsize=12)
        ax2.set_ylabel('Memory Usage (MB)', fontsize=12)
        ax2.set_title('Space Complexity', fontsize=13, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()