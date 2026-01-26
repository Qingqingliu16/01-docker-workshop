import sys  #import sys to access command-line arguments, eg, pass a number into your pipeline when you run it
import pandas as pd

# sys.argv is the list of command-line arguments used to start the script.
# sys.argv[0] is always the script name (or path).Everything after that are the arguments you passed in.
# python pipeline.py 3   => sys.argv = ['pipeline.py', '3'] => sys.argv[1] = '3'

print("arguments", sys.argv)

month = int(sys.argv[1])
print(f"Running pipeline for month {month}")

df = pd.DataFrame({"day": [1, 2], "num_passengers": [3, 4]})
df["month"] = month


print(df.head())

# df.to_parquet(f"output_month_{sys.argv[1]}.parquet")
df.to_parquet(f"output_month_{month}.parquet")