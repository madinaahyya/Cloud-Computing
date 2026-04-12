import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader)

for row in reader:
    try:
        conditions = row[9]
        temp = float(row[4])

        cond_list = conditions.split(",")

        for cond in cond_list:
            cond = cond.strip()

            # ambil yang penting aja
            if cond in ["Rain", "Partially cloudy"]:
                print(f"{cond}\t{temp}")

    except:
        continue