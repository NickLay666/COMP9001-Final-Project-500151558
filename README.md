# COMP9001 Final Project - Smart File Organizer

A Python-based automation tool designed to instantly transform digital clutter into structured success. 

## How It Works
The program scans a user-specified directory and intelligently categorizes files into dedicated folders based on their extensions:
- **Documents**: `.pdf`, `.txt`, `.docx`
- **Images**: `.jpg`, `.png`
- **Data**: `.csv`, `.xlsx`, `.xls`

## Advanced Concepts Implemented
1. **File I/O & OS Module**: For scanning directory contents, tracking file attributes, and safely moving items to their respective destinations.
2. **Robust Exception Handling**: Implements `try...except` blocks to smoothly capture potential path issues or file-permission conflicts without crashing.

## Instructions
1. Run the Python script.
2. When prompted, copy and paste the full directory path you wish to organize.
3. The program will automatically sort the files and create folders if they do not exist.
