from pathlib import Path


def analyze_sales(input_path, output_dir):
    # Implement this function using the requirements in 01_prompt.txt.
    raise NotImplementedError("Implement the analytics requirements")


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    analyze_sales(folder / "sales_input.csv", folder / "output")
