import os

# Set the path to your folder
folder_path = r'C:\MBS\Database\03_loadcases\COMPLETE'

# Define the suffix to remove
suffix_to_remove = '_files'

# Get all subfolder names
folder_names = [name for name in os.listdir(folder_path) if os.path.isdir(os.path.join(folder_path, name))]

# Remove the suffix from each folder name if it exists
cleaned_names = [name[:-len(suffix_to_remove)] if name.endswith(suffix_to_remove) else name for name in folder_names]

# Print the cleaned list
for name in cleaned_names:
    print(name)
