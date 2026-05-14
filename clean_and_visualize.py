# This is a simple example of data cleaning and visualization in Python using pandas and matplotlib. We will create a sample dataset, clean it, and visualize the results.


import pandas as pd
import matplotlib.pyplot as plt

#data
messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales": ["150", "200", "175", "300", "200",
              "180", "250", "abc", "100", "-50"],
    "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
             "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region": ["North", "South", "north", "East", "South",
               "West", "east", "North", "South", "West"],
})

# Clean the data: standardize names/regions, convert types, handle missing/invalid values, and remove duplicates.
messy['product'] = messy['product'].str.strip().str.title()  # Standardize product names
messy['region'] = messy['region'].str.strip().str.title()  # Standardize region names
messy['sales'] = pd.to_numeric(messy['sales'], errors='coerce')  # Convert sales to numeric, set invalid to NaN     
messy['date'] = pd.to_datetime(messy['date'], errors='coerce')  # Convert date to datetime, set invalid to NaT
messy.dropna(subset=['product', 'sales', 'date'], inplace=True)  # Remove rows with missing critical values
messy = messy[messy['sales'] >= 0]  # Remove rows with negative sales
messy.drop_duplicates(inplace=True)  # Remove duplicate rows

# Analyze and visualize: total sales per product(bar), daily sales trends(line), and regional sales distribution(histogram).
# Total sales per product
sales_per_product = messy.groupby('product')['sales'].sum()
sales_per_product.plot(kind='bar', title='Total Sales per Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.show()

# Daily sales trends
daily_sales = messy.groupby('date')['sales'].sum()
daily_sales.plot(kind='line', title='Daily Sales Trends')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.show()

# Regional sales distribution
messy['region'].value_counts().plot(kind='hist', title='Regional Sales Distribution')
plt.xlabel('Region')
plt.ylabel('Frequency')
plt.show()

