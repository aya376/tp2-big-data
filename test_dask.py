import pandas as pd 
import dask.dataframe as dd 
import time
import os
import glob
from tabulate import tabulate

file_path = r"D:\2019-Oct.csv"
chunksize = 200000
results = []

# 1️⃣ Pandas + chunksize
start = time.time()
output_pandas = r"D:\full_data_pandas.csv"
reader = pd.read_csv(file_path, chunksize=chunksize)
total_rows = 0
for i, chunk in enumerate(reader):
    if i == 0:
        chunk.to_csv(output_pandas, index=False)
    else:
        chunk.to_csv(output_pandas, mode='a', header=False, index=False)
    total_rows += len(chunk)
end = time.time()
results.append(["Pandas + chunksize", total_rows, f"{end-start:.2f}", f"{os.path.getsize(output_pandas)/(1024**2):.2f}", output_pandas])

# 2️⃣ Dask
start = time.time()
output_dask_folder = r"D:\full_data_dask"
df = dd.read_csv(file_path)
df.to_csv(output_dask_folder + "/*.csv", index=False)
all_files = glob.glob(output_dask_folder + "/*.csv")
df_merged = pd.concat((pd.read_csv(f) for f in all_files), ignore_index=True)
output_dask_file = r"D:\full_data_dask_merged.csv"
df_merged.to_csv(output_dask_file, index=False)
end = time.time()
results.append(["Dask", len(df_merged), f"{end-start:.2f}", f"{os.path.getsize(output_dask_file)/(1024**2):.2f}", output_dask_file])

# 3️⃣ Pandas + gzip
start = time.time()
output_gzip = r"D:\full_data_compressed.csv.gz"
reader = pd.read_csv(file_path, chunksize=chunksize)
total_rows_gzip = 0
for i, chunk in enumerate(reader):
    if i == 0:
        chunk.to_csv(output_gzip, index=False, compression='gzip')
    else:
        chunk.to_csv(output_gzip, mode='a', header=False, index=False, compression='gzip')
    total_rows_gzip += len(chunk)
end = time.time()
results.append(["Pandas + gzip", total_rows_gzip, f"{end-start:.2f}", f"{os.path.getsize(output_gzip)/(1024**2):.2f}", output_gzip])

# جدول المقارنة
headers = ["الطريقة", "عدد الأسطر", "الوقت (ث)", "الحجم (MB)", "اسم الملف الناتج"]
print("\n📊 مقارنة الطرق الثلاثة:\n")
print(tabulate(results, headers=headers, tablefmt="grid"))
