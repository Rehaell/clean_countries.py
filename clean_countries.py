import os
import re

def get_valid_countries():
    """A list of common country names found in file naming conventions."""
    return {
        "Afghanistan", "Albania", "Algeria", "Argentina", "Australia", "Austria",
        "Belgium", "Brazil", "Bulgaria", "Canada", "Chile", "China", "Colombia",
        "Croatia", "Denmark", "Egypt", "Europe", "Finland", "France", "Germany",
        "Greece", "Hungary", "Iceland", "India", "Indonesia", "Ireland", "Israel",
        "Italy", "Japan", "Korea", "Luxembourg", "Mexico", "Netherlands", "New Zealand",
        "Norway", "Pakistan", "Peru", "Philippines", "Poland", "Portugal", "Romania",
        "Russia", "Saudi Arabia", "South Africa", "Spain", "Sweden", "Switzerland",
        "Taiwan", "Thailand", "Turkey", "UK", "USA", "Ukraine", "Vietnam", "World"
    }

def cleanup_with_listing():
    folder_path = input("Enter the root folder path: ").strip()
    folder_path = os.path.expanduser(folder_path)

    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return

    valid_list = get_valid_countries()

    while True:
        # Dictionary to store {Country: [List of Absolute Paths]}
        country_to_files = {} 
        country_pattern = re.compile(r'\((.*?)\)')
        
        # Walk through all subdirectories
        for root, dirs, files in os.walk(folder_path):
            for filename in files:
                matches = country_pattern.findall(filename)
                for match in matches:
                    cleaned_match = match.strip()
                    if cleaned_match in valid_list:
                        if cleaned_match not in country_to_files:
                            country_to_files[cleaned_match] = []
                        country_to_files[cleaned_match].append(os.path.join(root, filename))

        if not country_to_files:
            print("\nNo more files with recognized country names found. Exiting...")
            break

        # Display the Menu
        sorted_countries = sorted(country_to_files.keys())
        print("\n" + "="*30)
        print("   AVAILABLE COUNTRIES")
        print("="*30)
        print("00. Exit Script")
        for i, country in enumerate(sorted_countries, 1):
            count = len(country_to_files[country])
            print(f"{i:2}. {country:<15} ({count} files)")

        user_input = input("\nEnter number to select, or '00' to end: ").strip()
        
        if user_input == "00":
            print("Exiting...")
            break

        try:
            choice = int(user_input)
            selected_country = sorted_countries[choice - 1]
            target_files = country_to_files[selected_country]
            
            # --- LIST FILES BEFORE REMOVING ---
            print(f"\n[ LISTING FILES FOR: {selected_country} ]")
            print("-" * 50)
            for f_path in target_files:
                # Displays the path relative to the root folder for clarity
                relative_path = os.path.relpath(f_path, folder_path)
                print(f" FOUND: {relative_path}")
            print("-" * 50)
            print(f"Total: {len(target_files)} files.")

            # Confirmation
            confirm = input(f"\nAre you SURE you want to delete these {len(target_files)} files? (y/n): ").lower()
            
            if confirm in ['y', 'yes']:
                for f_path in target_files:
                    try:
                        os.remove(f_path)
                    except Exception as e:
                        print(f"Error deleting {f_path}: {e}")
                print(f"\nSuccessfully removed all '{selected_country}' files.")
            else:
                print("\nDeletion cancelled. Returning to menu.")
                
        except (ValueError, IndexError):
            print("\n[!] Invalid selection. Please choose a number from the list.")

if __name__ == "__main__":
    cleanup_with_listing()