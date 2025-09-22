#!/usr/bin/env python3
import re
import sys
import argparse
import os

def process_file(input_filename):
    """
    Process input file and create two output files:
    - dic_en.txt: removes pattern before /
    - dic_jp.txt: removes pattern after /
    """

    # Remove existing output files if they exist
    if os.path.exists('dic_jp.txt'):
        os.remove('dic_jp.txt')
    if os.path.exists('dic_en.txt'):
        os.remove('dic_en.txt')

    # Process for dic_en.txt (remove everything from 《 to /)
    with open(input_filename, 'r', encoding='shift_jis', errors='ignore') as infile:
        with open('dic_en.txt', 'w', encoding='shift_jis') as outfile:
            for line in infile:
                # Remove everything from 《 to /
                processed_line = re.sub(r'《[^/]*/', '', line)
                # Remove 》 characters
                processed_line = re.sub(r'》', '', processed_line)
                outfile.write(processed_line)
    
    # Process for dic_jp.txt (remove everything from / to 》)
    with open(input_filename, 'r', encoding='shift_jis', errors='ignore') as infile:
        with open('dic_jp.txt', 'w', encoding='shift_jis') as outfile:
            for line in infile:
                # Remove everything from / to 》
                processed_line = re.sub(r'/[^》]*》', '', line)
                # Remove 《 characters
                processed_line = re.sub(r'《', '', processed_line)
                outfile.write(processed_line)

def main():
    parser = argparse.ArgumentParser(description='Process dictionary file and create two output files')
    parser.add_argument('input_file', help='Input dictionary file (e.g., dic_jp_en.txt)')
    
    args = parser.parse_args()
    
    try:
        process_file(args.input_file)
        print(f"Successfully created dic_en.txt and dic_jp.txt from {args.input_file}")
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error processing file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()