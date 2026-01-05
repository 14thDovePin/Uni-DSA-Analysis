from benchmark import AlgorithmBenchmark
from dataset_generator import DataSetGenerator

from sorting_algorithms.binary_search_tree import bst_sort
from sorting_algorithms.heap_sort import heap_sort
from sorting_algorithms.merge_sort import merge_sort
from sorting_algorithms.quick_sort import quick_sort


def main():
    print("=" * 60)
    print("SORTING ALGORITHM BENCHMARK")
    print("=" * 60)
    print()

    # Generate datasets (4 progressively larger datasets)
    print("Generating datasets...")
    generator = DataSetGenerator()
    datasets = generator.dataset

    print(f"Generated {len(datasets)} datasets with sizes:")
    for i, dataset in enumerate(datasets, 1):
        print(f"  Dataset {i}: {len(dataset)} elements")
    print()

    # Define algorithms to test
    algorithms = {
        'BST_Sort': bst_sort,
        'Heap_Sort': heap_sort,
        'Merge_Sort': merge_sort,
        'Quick_Sort': quick_sort,
        'Python_Timsort': sorted
    }

    print(f"Testing {len(algorithms)} algorithms:")
    for algo_name in algorithms.keys():
        print(f"  - {algo_name}")
    print()
    print(f"Each test will run 5 times for statistical validity")
    print()
    print("=" * 60)
    print("RUNNING BENCHMARKS...")
    print("=" * 60)
    print()

    # Initialize benchmark with 5 runs per test
    benchmark = AlgorithmBenchmark(num_runs=5)

    # Run benchmarks
    benchmark.run_full_benchmark(algorithms, datasets)

    print()
    print("=" * 60)
    print("SAVING DATA...")
    print("=" * 60)
    print()

    # Save data in multiple formats
    benchmark.save_to_csv('output/benchmark_results.csv')
    benchmark.save_summary_statistics('output/summary_statistics.csv')
    benchmark.save_spss_format('output/spss_data.csv')

    # Print summary table
    benchmark.print_summary_table()

    print()
    print("=" * 60)
    print("GENERATING PLOTS...")
    print("=" * 60)
    print()

    # Generate plots
    print("Creating time complexity plot...")
    benchmark.plot_time_complexity('output/time_complexity.png')

    print("Creating space complexity plot...")
    benchmark.plot_space_complexity('output/space_complexity.png')

    print("Creating 4-dataset side-by-side comparison...")
    benchmark.plot_four_dataset_comparison('output/four_dataset_comparison.png')

    print()
    print("=" * 60)
    print("BENCHMARK COMPLETE!")
    print("=" * 60)
    print()
    print("Files created:")
    print("  - output/benchmark_results.csv (raw data)")
    print("  - output/summary_statistics.csv (mean, std, min, max)")
    print("  - output/spss_data.csv (SPSS-ready format)")
    print("  - output/time_complexity.png")
    print("  - output/space_complexity.png")
    print("  - output/four_dataset_comparison.png")


if __name__ == "__main__":
    main()
