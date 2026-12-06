import csv
import seaborn as sns
import matplotlib.pyplot as plt

# Open csv file penguins.csv from Data_for_penguins
with open("Data_for_penguins/penguins.csv", "r") as file:

    # Read the csv
    reader = csv.reader(file)

    # Skip first line
    next(reader)

    # Creates two list
    adelie = []
    chinstrap = []

    # Read each row
    for row in reader:

        # Check if the row is empty
        if len(row) == 0:
            continue

        # If the rows info is for Adelies then it appends the body mass to the list adelie
        if row[0] == "Adelie":

            # If the column of row 5 has is not empty then it appends the info
            if row[5] != "":
                adelie.append(float(row[5]))

        # If the rows info is for the Chinstrap then it appends the body mass to the list chinstrap
        elif row[0] == "Chinstrap":

            # If the column of row 5 has is not empty then it appends the info
            if row[5] != "":
                chinstrap.append(float(row[5]))

# Create density plots
sns.kdeplot(adelie)
sns.kdeplot(chinstrap)

# Add title and labels
plt.title("Penguin Body Mass Distribution")

# Makes the x label as body mass and the y label as Density
plt.xlabel("Body Mass (g)")
plt.ylabel("Density")

# Makes a legend of the Adelie and chinstrap plot
plt.legend(["Adelie", "Chinstrap"])

# Shows the graph
plt.show()