import csv
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import seaborn as sns

def load_data(filename: str) -> list:
    """Load the input data."""
    data = []

    with open(filename,"r") as file:
        reader = csv.reader(file)
        next(reader)
        for line in reader:
            data.append(line)
    
    return data

def process_data(data: list) -> tuple:
    """Clean and process the data."""
    species = []
    island = []
    bill_length = []
    bill_depth = []
    flipper_length = []
    body_mass = []
    sex = []

    for line in data:
        if "" not in line:
            species.append(line[0])
            island.append(line[1])
            bill_length.append(float(line[2]))
            bill_depth.append(float(line[3]))
            flipper_length.append(float(line[4]))
            body_mass.append(float(line[5]))
            sex.append(line[6])

    return species, island, bill_length, bill_depth, flipper_length, body_mass, sex

def model_linear_data(X, Y):
    """Apply linear regression."""
    model = LinearRegression()
    model.fit(X, Y)

    r2 = model.score(X, Y)
    print("Linear Regression R-squared:", r2)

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

    r2 = model.score(X_poly, Y)
    print("Polynomial Regression R-squared:", r2)

    return X_smooth, y_smooth

def plot_data(X, y, X_predict, y_predict, data_label):
    """Generate the required visualizations."""
    plt.scatter(X, y, color='blue', label='Actual Data')
    plt.plot(X_predict, y_predict, color='red', label=data_label)
    plt.xlabel('Flipper Length (mm)')
    plt.ylabel('Body Mass (g)')
    plt.title("Penguin Body Mass vs Flipper Length")
    plt.legend()
    plt.show()
def density_graph(data):
    """Plot the Density graph."""
    sns.kdeplot(data)

    # Add title and labels
    plt.title("Penguin Body Mass Distribution")

    # Makes the x label as body mass and the y label as Density
    plt.xlabel("Body Mass (g)")
    plt.ylabel("Density")

    # Makes a legend of the Adelie and chinstrap plot
    plt.legend(["penguins"])

    # Shows the graph
    plt.show()

def save_results(a,data):
    """Save the results to a CSV file."""
    with open(f"{a}.csv", "w", newline = "") as file:
        writer = csv.writer(file)
        data_array = np.array(data)
        if data_array.ndim == 1:
            for value in data_array:
                writer.writerow([value])
        elif data_array.ndim == 2:
            for row in data_array:
                writer.writerow(list(row))
    pass

def main():
    data = load_data("Data/penguins.csv")
    species, island, bill_length, bill_depth, flipper_length, body_mass, sex = process_data(data)

    flipper_length = np.array(flipper_length).reshape(-1,1)
    body_mass = np.array(body_mass)

    body_mass_linear = model_linear_data(flipper_length, body_mass)
    flipper_length_poly, body_mass_poly = model_poly_data(flipper_length, body_mass)

    plot_data(flipper_length, body_mass, flipper_length, body_mass_linear, "Linear Regression")
    plot_data(flipper_length, body_mass, flipper_length_poly, body_mass_poly, "Polynomial Regression (Degree 2)")
    density_graph(body_mass)
    save_results("body_mass",body_mass)
    save_results("body_mass_linear",body_mass_linear)
    save_results("body_mass_poly",body_mass_poly)
    save_results("flipper_length",flipper_length)
    save_results("flipper_length_poly",flipper_length_poly)

main()

