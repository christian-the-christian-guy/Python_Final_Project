import csv
import matplotlib.pyplot as plt


ranks = []
nums = []
intervals = []

with open("Data/1m.csv","r") as file:
    reader = csv.reader(file)

    next(reader)
    
    for line in reader:
        ranks.append(int(line[0]))
        nums.append(int(line[1]))
        intervals.append(int(line[2]))
        if int(line[0]) > 10:
            break

    plt.scatter(ranks, nums)
    plt.scatter(ranks, intervals)

    plt.show()



