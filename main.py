#Import all necessary libraries
import csv
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import seaborn as sns

# Define a function load_data to transfer all the data from a csv file into a list
def load_data(filename: str) -> list:
    """Load the input data."""
    data = []

    with open(filename,"r") as file:
        reader = csv.reader(file)
        next(reader)
        for line in reader:
            data.append(line)
    
    return data

# Define a function process_data that will separate the data into corresponding lists
def process_data(data: list) -> tuple:
    """Clean and process the data."""
    # These are all three data types that are found in the file
    species = []
    flipper_length = []
    body_mass = []

    for line in data:
        if line[0] != "" and line[4] != "" and line[5] != "":
            species.append(line[0])
            flipper_length.append(float(line[4]))
            body_mass.append(float(line[5]))

    return species, flipper_length, body_mass

# Define a function model_linear_data that takes two arguments and creates a linear regression model
def model_linear_data(X, Y):
    """Apply linear regression."""
    model = LinearRegression()
    model.fit(X, Y)

    r2 = model.score(X, Y)
    print(f"Linear slope: {model.coef_[0]:.2f}")
    print(f"Linear Regression R-squared: {r2:.3f}")

    return model.predict(X)

# Define a function model_poly_data that takes two arguments and creates a polynomial regression model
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
    print(f"Quadratic coef: {model.coef_[1]:.3f}")
    print(f"Polynomial Regression R-squared: {r2:.3}")

    y_pred = model.predict(X_poly)

    return X_smooth, y_smooth, y_pred

# Define a function that takes 5 arguments that will plot all the data into a graph and save it as a png
def plot_data(X, y, X_predict, y_predict, data_label):
    """Generate the required visualizations."""
    plt.scatter(X, y, color='blue', label='Actual Data')
    plt.plot(X_predict, y_predict, color='red', label=data_label)
    plt.xlabel('Flipper Length (mm)')
    plt.ylabel('Body Mass (g)')
    plt.grid()
    plt.title("Penguin Body Mass vs Flipper Length")
    if len(X_predict) > 0 and len(y_predict) > 0: # Only sets a legend if there is a prediction curve
        plt.legend()
    plt.savefig(f"Penguin Body Mass vs Flipper Length {data_label} Graph.png")
    plt.show()

# Define a function that will separate and group all the individuals and their corresponding data into their species
def split_data_by_species(species, data) -> tuple:
    """Group data by penguin species."""
    species_1 = []
    species_2 = []
    species_3 = []

    data = data.ravel() # Resets the list to 1 dimentional list
    
    for i in range(len(species)):
        if   species[i] == "Adelie"   : species_1.append(data[i])
        elif species[i] == "Chinstrap": species_2.append(data[i])
        elif species[i] == "Gentoo"   : species_3.append(data[i])

    return species_1,species_2,species_3

# Define a function that will plot a density graph including all three species and their population distribution
def plot_density_graph(species_1, species_2, species_3, label, unit):
    """Plot a density graph."""
    sns.kdeplot(species_1)
    sns.kdeplot(species_2)
    sns.kdeplot(species_3)

    plt.title(f"Penguin {label} Distribution")
    plt.xlabel(f"{label} ({unit})")
    plt.ylabel("Density")
    plt.grid()
    plt.legend(["Adelie", "Chinstrap", "Gentoo"])
    plt.savefig(f"{label} Density Graph.png")
    plt.show()

#Define a function that will save all cleaned and processed results onto a csv files and calculates residuals
def save_results(filename : str, species, flipper_length, body_mass, linear_body_mass, poly_body_mass):
    """Save the results to a CSV file."""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["species","flipper_length_mm","body_mass_g","linear_pred","poly_pred","linear_residual","poly_residual"])

        linear_residual = []
        poly_residual = []

        for i in range(len(flipper_length)):
            linear_residual.append(body_mass[i] - linear_body_mass[i]) # Calculate residuals for both regressions
            poly_residual.append(body_mass[i] - poly_body_mass[i])

            writer.writerow([species[i],flipper_length[i][0],body_mass[i],f"{linear_body_mass[i]:.2f}",
                             f"{poly_body_mass[i]:.2f}",f"{linear_residual[i]:.2f}",f"{poly_residual[i]:.2f}"])

        print(f"Average linear regression residual: {sum(abs(num) for num in linear_residual)/len(linear_residual):.2f} grams.")
        print(f"Average polynomial regression residual: {sum(abs(num) for num in poly_residual)/len(poly_residual):.2f} grams.")

# Define a main function that will call every other function in order and compute the project.
def main():
    # Import data and appoint variables
    data = load_data("Data/penguins.csv")
    species, flipper_length, body_mass = process_data(data)

    # Convert data into NumPy arrays
    flipper_length = np.array(flipper_length).reshape(-1,1)
    body_mass = np.array(body_mass)

    # Create the regressions
    body_mass_linear = model_linear_data(flipper_length, body_mass)
    flipper_length_poly, body_mass_poly, body_mass_poly_pred = model_poly_data(flipper_length, body_mass)

    # Display scatter graphs
    plot_data(flipper_length, body_mass, [], [], "Scatter Plot")
    plot_data(flipper_length, body_mass, flipper_length, body_mass_linear, "Linear Regression")
    plot_data(flipper_length, body_mass, flipper_length_poly, body_mass_poly, "Polynomial Regression (Degree 2)")

    # Appoint flipper length and body mass to each separate species
    flipper_length_a, flipper_length_c, flipper_length_g = split_data_by_species(species, flipper_length)
    body_mass_a, body_mass_c, body_mass_g = split_data_by_species(species, body_mass)

    # Print the averages of flipper length and body mass for each seperate species
    print(f"Average Adelie Flipper Length: {sum(flipper_length_a)/len(flipper_length_a):.1f}")
    print(f"Average Chinstrap Flipper Length: {sum(flipper_length_c)/len(flipper_length_c):.1f}")
    print(f"Average Gentoo Flipper Length: {sum(flipper_length_g)/len(flipper_length_g):.1f}")

    print(f"Average Adelie Body Mass: {sum(body_mass_a)/len(body_mass_a):.1f}")
    print(f"Average Chinstrap Body Mass: {sum(body_mass_c)/len(body_mass_c):.1f}")
    print(f"Average Gentoo Body Mass: {sum(body_mass_g)/len(body_mass_g):.1f}")

    # Display density graphs
    plot_density_graph(flipper_length_a, flipper_length_c, flipper_length_g, "Flipper Length", "mm")
    plot_density_graph(body_mass_a, body_mass_c, body_mass_g, "Body Mass", "g")

    # Save results into a csv file
    save_results("results.csv", species, flipper_length, body_mass, body_mass_linear, body_mass_poly_pred)

# Call main function and execute the program
main()
