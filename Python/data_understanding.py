import pandas as p
matches = p.read_csv(r"Data/Raw/matches.csv")
deliveries = p.read_csv(r"Data/Raw/deliveries.csv")
print("Matches shape:", matches.shape) # shape function to read data in rows and columns form
print("Deliveries shape:", deliveries.shape)
print("\nMatches:")
print(matches.head()) #As no value is given, 5 elements are printed

print("\nDeliveries:")
print(deliveries.head())

# Columns
print("\nMatch columns:")
print(matches.columns)

print("\nDelivery columns:")
print(deliveries.columns)

# Missing values
print("\nMissing values in matches:",matches.isnull().sum())

print("\nMissing values in deliveries:",deliveries.isnull().sum())
