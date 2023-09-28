#Comparing Trajectory results for several datasets involves extracting key information such as #pseudotime values and other trajectory-related data from each dataset and then performing #comparative analyses.
#Here's a comprehensive Python script that demonstrates how to extract and save important information for comparing Slingshot results across multiple datasets

# try in the same way for tscan and monocle



import os
import pandas as pd
import numpy as np
from rpy2 import robjects
from rpy2.robjects import pandas2ri
from rpy2.robjects import r

# Set up R environment
pandas2ri.activate()
robjects.r('''
    # Load necessary R libraries
    library(slingshot)
    library(SingleCellExperiment)
    library(dplyr)
''')

# Define a list of dataset directories (replace with actual paths)
dataset_dirs = ['dataset1', 'dataset2', 'dataset3']

# Create a DataFrame to store comparative results
comparison_results = pd.DataFrame(columns=['Dataset', 'Cell_ID', 'Pseudotime'])

# Loop through each dataset
for dataset_dir in dataset_dirs:
    # Load and preprocess your single-cell RNA-seq data for the current dataset
    # Replace 'your_data_file.csv' with the actual file path and preprocessing steps
    data = pd.read_csv(os.path.join(dataset_dir, 'your_data_file.csv'))
    
    # Convert data to an R matrix
    r_data = pandas2ri.py2ri(data)
    
    # Create a SingleCellExperiment object
    robjects.r.assign('data', r_data)
    robjects.r(f'''
        sce <- SingleCellExperiment(
          assays = list(counts = data),
          colData = DataFrame(cell_id = colnames(data))
        )
    ''')
    
    # Perform Slingshot trajectory inference
    robjects.r('slingshot_results <- slingshot(sce, cluster_column = "cluster_cells")')
    
    # Extract pseudotime values
    pseudotime = r['slingshot_results$pseudotime']
    
    # Create a DataFrame for the current dataset's results
    dataset_results = pd.DataFrame({'Cell_ID': data.columns, 'Pseudotime': pseudotime})
    
    # Add a 'Dataset' column to identify the source dataset
    dataset_results['Dataset'] = dataset_dir
    
    # Append the dataset's results to the comparison_results DataFrame
    comparison_results = pd.concat([comparison_results, dataset_results], ignore_index=True)

# Save the comparative results to a CSV file
comparison_results.to_csv('slingshot_comparison_results.csv', index=False)

print("Slingshot comparison results saved successfully.")

 

