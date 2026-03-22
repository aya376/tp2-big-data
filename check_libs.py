try:
    import pandas
    print("✅ مكتبة pandas موجودة")
    import dask
    print("✅ مكتبة dask موجودة")
    import tabulate
    print("✅ مكتبة tabulate موجودة")
    import psutil
    print("✅ مكتبة psutil موجودة")
except ImportError as e:
    print("❌ مكتبة ناقصة:", e)
