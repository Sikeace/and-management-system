def writebill(name, random, day, month, year, hour, minute, second, rentduration, data, rentkitta):
    '''Function to write a bill for land rental'''
    # Open a file with a unique name based on random value and customer name
    billfile = open(str(random) + name +".txt", "w")  
    # Write bill details to the file
    billfile.write("\n\nBill Details:\n")
    billfile.write("Name: " + name + "\n")
    billfile.write("Unique Value: " + random + "\n")
    billfile.write("Date and Time: " + str(day) + ":" + str(month) + ":" + str(year) + "\t" + str(hour) + ":" + str(minute) + ":" + str(second) + "\n")
    billfile.write("Land rented for: " + str(rentduration) + " months\n")
    totalamount = 0
    # Loop through data to find the matching land and calculate total amount
    for line in data:
        if int(rentkitta) == int(line[0]):
            billfile.write("Kitta Number: " + line[0] + "\n")
            billfile.write("Anna Details of land: " + line[3] + "\n")
            billfile.write("Direction of land: " + line[2] + "\n")
            billfile.write("Location: " + line[1] + "\n")
            totalamount += float(line[4]) * float(rentduration)
            billfile.write("Total Amount: " + str(totalamount) + "\n")
    print("Invoice generated successfully: " + str(random) + name + ".txt")

def generatereturninvoice(name, random, data, returnduration, returnkitta, t_amount):
    '''Function to generate a return invoice'''
    # Open a file for return invoice with a unique name
    invoicefile = open("Return" + str(random) + ".txt", "w")  
    # Write return bill details to the file
    invoicefile.write("\n\nReturn Bill Details:\n")
    invoicefile.write("Name: " + name + "\n")
    invoicefile.write("Unique Value: " + random + "\n")
    invoicefile.write("Duration of rent: " + str(returnduration) + " months\n")
    # Loop through data to find the matching land for return
    for i in data:
        if int(returnkitta) == int(i[0]):
            invoicefile.write("Kitta Number: " + i[0] + "\n")
            invoicefile.write("Anna Details of land: " + i[3] + "\n")
            invoicefile.write("Direction of land: " + i[2] + "\n")
            invoicefile.write("Location: " + i[1] + "\n")
            invoicefile.write("Land price: "+ i[4] + "\n")
            break
    # Calculate total amount including late fee
    totalamount = t_amount + (0.1* int(i[4]) )  
    invoicefile.write("Total Amount: Rs" + str(totalamount) + "\n")
    print("Return Invoice generated successfully: Returnbill.txt")

def update_file(data):
    '''Function to update the land data file'''
    # Open the land data file in write mode
    with open("land.txt", "w") as file:
        # Write each land data to the file
        for land in data:
            file.write(",".join(land) + "\n")
