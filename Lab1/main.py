import csv
import random
import statistics
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

for i in range(1, 6):
    with open(f'f{i}.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Категория', 'значение'])
        for j in range(100):
            category = random.choice(['A', 'B', 'C', 'D'])
            value = random.uniform(-1000.0, 1000.0)
            writer.writerow([category, value])


def readfile(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = [(row['Категория'], float(row['значение'])) for row in reader]
    return data


def processing(filename):
    data = readfile(filename)
    mydict = defaultdict(list)
    resdict = {}
    for row in data:
        mydict[row[0]].append(row[1])
    for key in mydict.keys():
        if len(mydict[key]) > 1:
            median = statistics.median(mydict[key])
            stdev = statistics.stdev(mydict[key])
        elif len(mydict[key]) == 1:
            median = mydict[key][0]
            stdev = 0.0
        else:
            median = stdev = 0.0
        resdict[key] = (median, stdev)
    return filename, resdict


with ThreadPoolExecutor(max_workers = 5) as executor:
    futures = []
    for i in range(1, 6):
        futures.append(executor.submit(processing, f'f{i}.csv'))
    results = [future.result() for future in futures]

medians = defaultdict(list)
for filename, resdict in results:
    resstring = f"{filename}:\n"
    for key in sorted(resdict.keys()):
        resstring += f"\t{key}, {resdict[key][0]}, {resdict[key][1]}\n"
        medians[key].append(resdict[key][0])
    print(resstring)

resstring_global = "Итого:\n"
for key in sorted(medians.keys()):
    median = statistics.median(medians[key])
    stdev = statistics.stdev(medians[key])
    resstring_global += f"\t{key}, {median}, {stdev}\n"
print(resstring_global)

