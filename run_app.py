#!/usr/bin/env python3
"""
Simple launcher script for the PDF Filler Application
"""

import sys
import os

def main():
    print("PDF Filler Application Launcher")
    print("=" * 40)
    print("1. Run Advanced PDF Form Filler")
    print("2. Run Basic PDF Filler")
    print("3. Create Sample Template")
    print("4. Exit")
    print("=" * 40)
    
    while True:
        try:
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                print("Starting Advanced PDF Form Filler...")
                os.system("python pdf_form_filler.py")
                break
            elif choice == "2":
                print("Starting Basic PDF Filler...")
                os.system("python pdf_filler_app.py")
                break
            elif choice == "3":
                print("Creating sample template...")
                os.system("python create_template.py")
                print("Sample template created successfully!")
                break
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, 3, or 4.")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            break

if __name__ == "__main__":
    main()
