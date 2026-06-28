from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

def run_etl():
    extracted_data = extract_data('data/input.csv')
    transformed_data = transform_data(extracted_data)
    return_code = load_data(transformed_data,'output.csv')

if __name__ == "__main__":
    run_etl()