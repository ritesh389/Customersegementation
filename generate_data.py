import pandas as pd
import numpy as np

def generate_customer_data(num_samples=1000):
    np.random.seed(42)
    
    # 1. CustomerID
    customer_ids = np.arange(1, num_samples + 1)
    
    # 2. Age (Uniform distribution between 18 and 70)
    ages = np.random.randint(18, 71, size=num_samples)
    
    # 3. Gender (Random choice)
    genders = np.random.choice(['Male', 'Female', 'Other'], size=num_samples, p=[0.48, 0.48, 0.04])
    
    # 4. Region
    regions = np.random.choice(['North', 'South', 'East', 'West'], size=num_samples)
    
    # Let's create some underlying structures (clusters)
    # Cluster 1: Young, High Income, High Spending (Loyal High Spenders)
    # Cluster 2: Middle age, High Income, Low Spending (Careful Spenders)
    # Cluster 3: Young/Middle age, Low Income, High Spending (Careless Spenders / Bargain Hunters)
    # Cluster 4: Older, Low Income, Low Spending (Conservative)
    # We will blend these into the population.
    
    incomes = np.zeros(num_samples)
    spending_scores = np.zeros(num_samples)
    purchase_freq = np.zeros(num_samples)
    
    for i in range(num_samples):
        cluster = np.random.choice([1, 2, 3, 4], p=[0.25, 0.25, 0.30, 0.20])
        
        if cluster == 1: # High Income, High Spend
            incomes[i] = np.random.normal(90000, 15000)
            spending_scores[i] = np.random.normal(85, 10)
            purchase_freq[i] = np.random.normal(40, 10)
            ages[i] = np.random.randint(20, 40)
        elif cluster == 2: # High Income, Low Spend
            incomes[i] = np.random.normal(85000, 15000)
            spending_scores[i] = np.random.normal(30, 15)
            purchase_freq[i] = np.random.normal(10, 5)
            ages[i] = np.random.randint(35, 60)
        elif cluster == 3: # Low Income, High Spend
            incomes[i] = np.random.normal(35000, 10000)
            spending_scores[i] = np.random.normal(80, 15)
            purchase_freq[i] = np.random.normal(25, 8)
            ages[i] = np.random.randint(18, 35)
        else: # Low Income, Low Spend
            incomes[i] = np.random.normal(40000, 12000)
            spending_scores[i] = np.random.normal(20, 15)
            purchase_freq[i] = np.random.normal(5, 3)
            ages[i] = np.random.randint(45, 70)
            
    # Clip values to realistic bounds
    incomes = np.clip(incomes, 20000, 200000)
    spending_scores = np.clip(spending_scores, 1, 100)
    purchase_freq = np.clip(purchase_freq, 1, 100)
    
    # Introduce some missing values randomly to simulate real-world data
    missing_indices = np.random.choice(num_samples, size=int(num_samples * 0.05), replace=False)
    incomes[missing_indices] = np.nan
    
    missing_indices_spend = np.random.choice(num_samples, size=int(num_samples * 0.02), replace=False)
    spending_scores[missing_indices_spend] = np.nan
    
    df = pd.DataFrame({
        'CustomerID': customer_ids,
        'Age': ages,
        'Gender': genders,
        'Region': regions,
        'annual_income': incomes,
        'spending_score': spending_scores,
        'Purchase_Frequency': purchase_freq.astype(int)
    })
    
    # Add some duplicates
    df = pd.concat([df, df.sample(n=20, random_state=42)], ignore_index=True)
    
    return df

if __name__ == "__main__":
    df = generate_customer_data(1000)
    df.to_csv("customers.csv", index=False)
    print("Dataset 'customers.csv' generated with {} rows.".format(len(df)))
