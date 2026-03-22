from tabulate import tabulate

# Sample data just to confirm the table prints
results = [
    ["D:\\full_data_pandas.csv", "Pandas + chunksize", 2500000, "12.34", "45.60"],
    ["D:\\full_data_dask_merged.csv", "Dask", 2500000, "8.90", "45.60"],
    ["D:\\full_data_compressed.csv.gz", "Pandas + gzip", 2500000, "15.67", "12.30"]
]

headers = ["Output file", "Method", "Row count", "Time (s)", "Size (MB)"]

print("\n📊 Comparison of the three methods:\n")
print(tabulate(results, headers=headers, tablefmt="grid"))
