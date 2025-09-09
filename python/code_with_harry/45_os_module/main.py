import os

os.mkdir("data")
for i in range(0 , 10):
    os.mkdir(f"data/days{i + 1}")