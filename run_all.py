import subprocess
import sys

def run_command(cmd, description):
    print(f"========== Running: {description} ==========")
    try:
        subprocess.run(cmd, check=True, shell=True)
        print(f"========== Success: {description} ==========\n")
    except subprocess.CalledProcessError as e:
        print(f"========== Failed: {description} ==========")
        print(e)
        sys.exit(1)

if __name__ == "__main__":
    print("Starting Customer Segmentation Pipeline...\n")
    
    # 1. Run Data Generation (Optional if notebook does it, but good to have raw data)
    run_command(sys.executable + " generate_data.py", "Generating Initial Customer Dataset")
    
    # 2. Execute Jupyter Notebook to perform clustering and generate 'customers_segmented.csv'
    run_command(sys.executable + " -m jupyter nbconvert --execute customer_segmentation.ipynb --to notebook --inplace", "Running Analysis & Clustering via Notebook")
    
    # 3. Start Streamlit Dashboard
    print("========== Starting Streamlit Dashboard ==========")
    print("The dashboard will open in your browser automatically.")
    print("Press Ctrl+C in this terminal to stop the server.")
    subprocess.run(sys.executable + " -m streamlit run dashboard.py", shell=True)
