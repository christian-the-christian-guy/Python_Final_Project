import csv
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

def load_data(filename: str, n: int) -> list:
    """Load the input data."""
    data = []

    with open(filename,"r") as file:
        reader = csv.reader(file)
        next(reader)
        for line in reader:
            data.append(line)
            
            if len(data) >= n:
                break
    
    return data

def process_data(data: list) -> tuple:
    """Clean and process the data."""
    ranks = []
    nums = []
    intervals = []

    for line in data:
        ranks.append(int(line[0]))
        nums.append(int(line[1]))
        intervals.append(int(line[2]))

    ranks = np.array(ranks)
    nums = np.array(nums).reshape(-1,1)
    intervals = np.array(intervals).reshape(-1,1)

    return ranks, nums, intervals


def model_data(data):
    """Apply linear and polynomial regression."""
    pass


def plot_data(data):
    """Generate the required visualizations."""
    pass


def save_results(data):
    """Save the results to a CSV file."""
    pass


def main():
    data = load_data("Data/output.csv", 10)
    ranks, nums, intervals = process_data(data)
    # print(ranks)
    # print(nums)
    # print(intervals)
    # modeled = model_data(processed)
    # plot_data(modeled)
    # save_results(modeled)

main()


