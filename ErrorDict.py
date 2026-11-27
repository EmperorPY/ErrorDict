# --- 1. IMPORTS ---
import json                 # Built-in module to read and parse JSON files
import os                   # Built-in module to safely handle file paths across Windows/Mac/Linux
import customtkinter as ctk # Modern UI library built on top of Tkinter
import pyperclip            # Cross-platform module to read text from your clipboard

# --- 2. WINDOW SETUP ---
root = ctk.CTk()                        # Create the main application window
root.title("ErrorDict")                 # Set the text shown in the window's title bar
root.geometry("500x600")                # Set the starting window size (500px wide x 600px tall)
ctk.set_appearance_mode("dark")         # Force dark mode theme for the UI

# --- 3. LOAD THE JSON DATA ---
# Find the exact folder where this Python script is saved
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build the full file path to 'errors.json' inside that same folder
json_file = os.path.join(script_dir, "errors.json")

# Open the JSON file in read mode ("r") with UTF-8 encoding (prevents special character crashes)
with open(json_file, "r", encoding="utf-8") as f:
    # Convert the raw JSON text into a Python list and store it in 'errors'
    errors = json.load(f)


# --- 4. BUTTON CLICK FUNCTION ---
def paste_error():
    # Grab text from clipboard, remove extra spaces/newlines (.strip), and make lowercase (.lower)
    query = pyperclip.paste().strip().lower()
    
    # Wipe any previous results from the textbox (from line 0, char 0 to the very end)
    result_box.delete("0.0", "end")

    # Loop through every entry in the loaded JSON list one by one
    for item in errors:
        # Convert the entry into a plain string so we can search inside it
        text = str(item)
        
        # Check two things: 
        # 1. 'query' is not empty (prevents dumping the whole file on an empty clipboard)
        # 2. The copied text appears anywhere inside the lowercase entry
        if query and query in text.lower():
            # Add the matching entry to the bottom ("end") of the textbox + 2 blank lines
            result_box.insert("end", text + "\n\n")

    # Check if the textbox is still empty after the loop finished
    if not result_box.get("0.0", "end").strip():
        # If nothing matched, display a fallback message at the top-left ("0.0")
        result_box.insert("0.0", "No matches found.")


# --- 5. GUI WIDGETS (VISUAL ELEMENTS) ---
# Main title label placed at the top of the window
ctk.CTkLabel(root, text="ErrorDict", font=("Inter", 50)).pack()

# Subtitle label; wraplength=300 forces text onto a new line once it hits 300px wide
ctk.CTkLabel(
    root,
    text="A collection of common errors and their solutions to minimise token usage and improve efficiency",
    font=("Inter", 20),
    wraplength=300,
).pack(pady=10)  # pady=10 adds 10px of vertical breathing room above and below

# Button that triggers the 'paste_error' function whenever clicked (notice no parentheses!)
ctk.CTkButton(root, text="Paste Error", command=paste_error).pack(pady=10)

# Scrollable textbox to display results; wrap="word" prevents words from splitting mid-letter
result_box = ctk.CTkTextbox(root, font=("Inter", 14), wrap="word")
# fill="both" and expand=True make the box stretch if you resize the window; padx adds side margins
result_box.pack(pady=10, padx=20, fill="both", expand=True)

# Footer instructions label; pady=(2, 10) adds 2px padding on top and 10px on the bottom
inst = ctk.CTkLabel(
    root,
    text="Instructions: Copy an error message and click 'Paste Error' and the script will show possible matches.",
    font=("Inter", 12),
    wraplength=400,
)
inst.pack(pady=(2, 10))

# --- 6. START THE APP ---
# Keep the window open and listen for clicks/events until the user closes it
root.mainloop()


