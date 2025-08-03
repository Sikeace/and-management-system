'''This is read.py'''

# Function to read land data from a file
def fileread():
    # Open the file in read mode
    file = open("land.txt", "r")
    
    
    listland = []
    
    # Loop through each line in the file
    for line in file:
      
        line = line.replace("\n", "")
        
        # Split the line into a list using comma as separator
        line = line.split(",")
        
        # Append the list representing a land to the listland
        listland.append(line)
    
    # Close the file
    file.close()
    
    # Return the list containing land data
    return listland
