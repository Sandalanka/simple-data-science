import pandas as pd
from pathlib import Path


def load_data(file_path):
    """
    Load CSV file into pandas DataFrame
    """
    return pd.read_csv(file_path, header=None)


def add_column_names(dataframe):
    """
    Add column names to DataFrame
    """

    column_names = [
        "symboling",
        "normalized-losses",
        "make",
        "fuel-type",
        "aspiration",
        "num-of-doors",
        "body-style",
        "drive-wheels",
        "engine-location",
        "wheel-base",
        "length",
        "width",
        "height",
        "curb-weight",
        "engine-type",
        "num-of-cylinders",
        "engine-size",
        "fuel-system",
        "bore",
        "stroke",
        "compression-ratio",
        "horsepower",
        "peak-rpm",
        "city-mpg",
        "highway-mpg",
        "price",
    ]

    dataframe.columns = column_names

    return dataframe


def save_data(dataframe, output_path):
    """
    Save processed DataFrame
    """
    dataframe.to_csv(output_path, index=False)


def main():

    input_file = Path("data/raw/Auto_vehicle.csv")
    output_file = Path("data/processed/auto_vehicle_new.csv")

    # Load data
    dataframe = load_data(input_file)

    # Display information
    print("\nFirst 5 Rows:")
    print(dataframe.head())

    print("\nShape:")
    print(dataframe.shape)

    print("\nLast 10 Rows:")
    print(dataframe.tail(10))

    # Add columns
    dataframe = add_column_names(dataframe)

    print("\nUpdated Data:")
    print(dataframe.head())

    # Save processed data
    save_data(dataframe, output_file)

    print(f"\nProcessed file saved to: {output_file}")


if __name__ == "__main__":
    main()