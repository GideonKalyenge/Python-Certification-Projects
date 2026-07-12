def add_setting(settings_dict, setting_tuple):
    # Unpack the tuple and convert both key and value to lowercase
    key, value = setting_tuple
    key = key.lower()
    value = str(value).lower()  # Ensuring value is treated as a string for lowercasing
    
    # Check if the key already exists in the dictionary
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    # If it doesn't exist, add it and return success message
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"

    # Test dictionary to store configuration preferences
test_settings = {'theme': 'dark', 'notifications': 'enabled'}

def update_setting(settings_dict, setting_tuple):
    # Unpack the tuple and convert both key and value to lowercase
    key, value = setting_tuple
    key = key.lower()
    value = str(value).lower()
    
    # Check if the key exists to update it
    if key in settings_dict:
        settings_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    
    # Return error if the key is not found
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings_dict, key):
    # Convert the key to lowercase
    key = key.lower()
    
    # Check if the key exists to delete it
    if key in settings_dict:
        del settings_dict[key]
        return f"Setting '{key}' deleted successfully!"
    
    # Return error if the key is not found
    return "Setting not found!"

def view_settings(settings_dict):
    # Check if the dictionary is empty
    if len(settings_dict) == 0:
        return "No settings available."
    
    # Start building the output string
    output = "Current User Settings:\n"
    
    # Loop through the dictionary, capitalizing the key for display
    for key, value in settings_dict.items():
        cap_key = key.capitalize()
        output += f"{cap_key}: {value}\n"
    
    # Strip the trailing newline for clean formatting
    return output

