# Name: GuanJie Chen
# Username: GuanJie Chen

import sys

# Show the number of non-empty lines in a text file
# Usage: python file_line_count.py <filename>
# Example: python file_line_count.py textexample.txt
# You must use the error messages precisely as defied below.

# filename is a command line argument 
file_name = ""

# Error message: "Usage: python file_line_count.py <filename.txt>"

# Open the file and read its content

# Error message: "File not found: python file_line_count.py {file_name}"

# count number of lines that are not blank
number_of_lines = 0

# success - report the number of lines

# Success message: "{file_name} has {number_of_lines} lines"

# Test on the 'text_example.txt' file. The answer should be 4.

import sys

if len(sys.argv) != 2:
    print("Usage: python file_line_count.py <filename.txt>")
    sys.exit(1)

file_name = sys.argv[1]

try:
    with open(file_name, 'r') as file:
        lines = file.readlines()
        number_of_lines = sum(1 for line in lines if line.strip() != '')
except FileNotFoundError:
    print(f"File not found: python file_line_count.py {file_name}")
    sys.exit(1)

print(f"{file_name} has {number_of_lines} lines")
