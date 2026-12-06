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

    ranks_np = np.array(ranks).reshape(-1,1)
    nums_np = np.array(nums)
    intervals_np = np.array(intervals).reshape(-1,1)

    return ranks_np, nums_np, intervals_np

def model_linear_data(X, Y):
    """Apply linear regression."""
    model = LinearRegression()
    model.fit(X, Y)

    return model.predict(X)

def model_poly_data(X, Y) -> tuple:
    """Apply polynomial regression."""

    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)
    model = LinearRegression()
    model.fit(X_poly, Y)

    X_smooth = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
    X_smooth_poly = poly.transform(X_smooth)
    y_smooth = model.predict(X_smooth_poly)

    return X_smooth, y_smooth

def plot_data(X, y, X_predict, y_predict, data_label):
    """Generate the required visualizations."""
    plt.scatter(X, y, color='blue', label='Actual Data')
    plt.plot(X_predict, y_predict, color='red', label=data_label)
    plt.xlabel('X')
    plt.ylabel('y')
    plt.legend()
    plt.show()

def save_results(data):
    """Save the results to a CSV file."""
    pass

def main():
    data = load_data("Data/prime_numbers.csv", 50)
    ranks, nums, intervals = process_data(data)
    # print(ranks)
    # print(nums)
    # print(intervals)
    nums_linear = model_linear_data(ranks, nums)
    ranks_poly, nums_poly = model_poly_data(ranks, nums)

    plot_data(ranks, nums, ranks, nums_linear, "Linear Regression")
    plot_data(ranks, nums, ranks_poly, nums_poly, "Polynomial Regression (Degree 2)")

main()


