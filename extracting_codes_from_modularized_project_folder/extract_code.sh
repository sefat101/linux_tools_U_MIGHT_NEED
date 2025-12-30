#!/bin/bash

# Define the output file
OUTPUT_FILE="project_code_dump.txt"

# Clear the output file if it exists
> "$OUTPUT_FILE"

echo "Extracting code from src directory..."

# Find all .h, .cpp, and .ino files in the src directory
# This avoids extracting binary files or hidden git folders
#change folder path and what types of file is there in your folder

find [[[[[[[[[[[[change this with your source folder path]]]]]]]]]]]]]]]]]]]]]] -type f \( -name "*.cpp" -o -name "*.h" -o -name "*.ino" \) | while read -r file; do
    echo "Processing: $file"
    
    # Add a header with the file path
    echo "================================================" >> "$OUTPUT_FILE"
    echo " FILE: $file" >> "$OUTPUT_FILE"
    echo "================================================" >> "$OUTPUT_FILE"
    
    # Append the file content
    cat "$file" >> "$OUTPUT_FILE"
    
    # Add some spacing for readability
    echo -e "\n\n" >> "$OUTPUT_FILE"
done

echo "Done! All code has been saved to $OUTPUT_FILE"
