import pandas as pd

file_path = r"D:\2019-Oct.csv"
chunksize = 200000
output_folder = r"D:\parts"

reader = pd.read_csv(file_path, chunksize=chunksize)

for i, chunk in enumerate(reader, start=1):
    output_file = f"{output_folder}\\part_{i}.csv"
    chunk.to_csv(output_file, index=False)
    print(f"✅ تم حفظ الجزء {i} في: {output_file} (عدد الأسطر = {len(chunk)})")

print("🎉 انتهى التقسيم! كل جزء محفوظ في مجلد:", output_folder)
