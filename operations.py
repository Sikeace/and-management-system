# Importing necessary modules
import datetime 
import write  
import read  

# Function to display land details
def landdisplay():
    # Reading land data from the file
    listland = read.fileread()
   
    print("kitta\tLocation\tSide\tArea\tPrice\tAvability\t")
    
    for i in range(len(listland)):
        for j in range(len(listland[i])):
            print(listland[i][j], end="\t")
        print("\n")

# Function to handle user input
def userInput():
    # Reading land data from the file
    data = read.fileread() 
    cond = True
    while cond:
        
        print("Enter '1' to rent land\nEnter '2' to return the land\nEnter '3' to exit")
        
        n = int(input("Please enter a value: "))
        
        # Rent land option
        if n == 1:
            landdisplay()
            inputmore = True
            while inputmore:
                print("\nYou have chosen to rent land\n")
                kittainput = input("Enter the Kitta number of land you want to rent: ")
                try:
                    num = int(kittainput)
                except ValueError:
                    print("Invalid Kitta number. Please enter a valid Kitta number.")
                    continue

                for i in range(len(data)):
                    if int(data[i][0]) == num:
                        if data[i][5].lower() == "available":
                            print("Land is available")
                            data[i][5] = "Not Available"

                            # Getting current date and time
                            day = str(datetime.datetime.now().day)
                            year = str(datetime.datetime.now().year)
                            month = str(datetime.datetime.now().month)
                            hour = str(datetime.datetime.now().hour)
                            minute = str(datetime.datetime.now().minute)
                            second = str(datetime.datetime.now().second)
                            microsecond = str(datetime.datetime.now().microsecond)

                            # Generating random value 
                            random = minute + second + microsecond
                            name = input("Enter your name : ")
                            
                            # Getting rent duration from user
                            while True:
                                rentdurationinput = input("Enter the number of months you want to rent the land for: ")
                                try:
                                    rentduration = int(rentdurationinput)
                                    break 
                                except ValueError:
                                    print("Invalid input. Please enter a valid number of months.")

                            # Printing rent details
                            print("Name of person : " + name + "(" + random + ")")
                            print("Date and time: " + day + ":" + month + ":" + year + "\t" + hour + ":" + minute + ":" + second )
                            print("Land rented for (" + str(rentduration) + ") months")
                            print("Monthly rate of land: " + data[i][4])
                            print("Kitta Number: " + data[i][0])
                            print("Anna Details of land: " + data[i][3])
                            print("Direction of land: " + data[i][2])
                            print("Location: " + data[i][1])
                            print("Land rented successfully.")
                            write.update_file(data)
                            write.writebill(name, random, day, month, year, hour, minute, second, rentduration, data, kittainput)
                            break
                        elif data[i][5].lower() == "not available":
                            print("Land is not available")
                        else:
                            print("Invalid Kitta number. Please enter a valid Kitta number.")

                inpute = input("Enter yes if continue or no to exit: ")
                if inpute.lower() == "no":
                    inputmore = False
                else:
                    inputmore = True 
        # Return land option
        elif n == 2:
            landdisplay()
            returnLand(data)  # Pass the random variable to returnLand
        # Exit option
        elif n == 3:
            print("Thank you for using our land management system")
            cond = False
        # Invalid option
        else:
            print("Invalid input!!! Please provide value as 1, 2, or 3")


# Function to handle returning land
def returnLand(data):
    # Getting current date and time
    day = str(datetime.datetime.now().day)
    year = str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    microsecond = str(datetime.datetime.now().microsecond)

    # Generating random value for unique identifier
    random = minute + second + microsecond
    # Reading land data from the file
    data = read.fileread() 
    rented = False
    for land in data:
        if land[5].lower() == "not available":
            rented = True
            break
    
    
    if not rented:
        print("You can only return land after renting it.")
        
    kittainput = input("Enter the Kitta number of land you want to return: ")
    try:
        num = int(kittainput)
    except ValueError:
        print("Invalid Kitta number. Please enter a valid Kitta number.")

    
    for i in range(len(data)):
        if int(data[i][0]) == num:
            
            if data[i][5].lower() == "not available":
                print("Land is currently rented")
                data[i][5] = "Available"
                returndurationinput = input("Enter the number of months the land was rented for: ")
                try:
                    returnduration = int(returndurationinput)
                except ValueError:
                    print("Invalid input. Please enter a valid number of months.")
                returndate = datetime.datetime.now()
                
                totalamount = int(data[i][4]) * returnduration
                
                name = input("Enter your name : ")
                print("Name of person : " + name)
                print("Date and time of return: " + str(returndate))
                print("Land returned successfully.")
                write.generatereturninvoice(name, random, data, returnduration, num ,totalamount)
                write.update_file(data)
                return
            elif data[i][5].lower() == "available":
                print("The land with Kitta number", num, "is already available. You cannot return it.")
                return
    print("Invalid Kitta number. Please enter a valid Kitta number.")

# Function to compile and execute the program
def compile():
    userInput() 
