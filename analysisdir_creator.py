
import os


# Define the root directory of your project
project_root = 'Analysis'

# Create the main project directory if it doesn't exist
if not os.path.exists(project_root):
    os.makedirs(project_root)
''''
# Create the data directory
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Create experiment directories within the data directory
experiments = ['experiment1', 'experiment2']
for experiment in experiments:
    experiment_dir = os.path.join(data_dir, experiment)
    os.makedirs(experiment_dir, exist_ok=True)
    
    # Create a metadata file for each experiment (metadata.yaml)
    metadata_file = os.path.join(experiment_dir, 'metadata.yaml')
    with open(metadata_file, 'w') as f:
        # Add metadata details (e.g., experiment information)
        f.write("Experiment: {}\n".format(experiment))
        # Add more metadata fields as needed
       '''''

# Create the analysis directory
analysis_dir = os.path.join(project_root, 'analysis')
os.makedirs(analysis_dir, exist_ok=True)

# Create subdirectories within the analysis directory
analysis_subdirs = ['trajectory_analysis', 'preprocessing', 'clustering']
for subdir in analysis_subdirs:
    subdir_path = os.path.join(analysis_dir, subdir)
    os.makedirs(subdir_path, exist_ok=True)

# Create subdirectories for each trajectory analysis method
trajectory_methods = ['slingshot', 'tscan', 'monocle']
for method in trajectory_methods:
    method_dir = os.path.join(analysis_dir, 'trajectory_analysis', method)
    os.makedirs(method_dir, exist_ok=True)
    analysis_script = f'{method}_script.R'
    
    with open(os.path.join(method_dir, analysis_script), 'w') as f:
        # Add project overview and instructions
            #f.write("# df$method\n")
        f.write(f'#This is the script for trajectory analysis with {method}\n')
        
    
# Create the results directory
results_dir = os.path.join(project_root, 'results')
os.makedirs(results_dir, exist_ok=True)

# Create subdirectories within the results directory (e.g., figures, tables)
results_subdirs = ['figures', 'tables']
for subdir in results_subdirs:
    subdir_path = os.path.join(results_dir, subdir)
    os.makedirs(subdir_path, exist_ok=True)

# Create a README.md file in the root directory if needed
readme_file = os.path.join(project_root, 'README.md')
if not os.path.exists(readme_file):
    with open(readme_file, 'w') as f:
        # Add project overview and instructions
        f.write("# Project Pipeline\n")
        f.write("This is the README for your project pipeline.")

# Create a requirements.txt file in the root directory if needed
requirements_file = os.path.join(project_root, 'requirements.txt')
if not os.path.exists(requirements_file):
    with open(requirements_file, 'w') as f:
        # Add Python and R dependencies
        f.write("# Python Dependencies\n")
        f.write("# R Dependencies\n")
        # Add dependencies as needed

print("Project directory structure created successfully.")


 

