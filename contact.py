phone = open("contact.txt", 'w') #here we use write to create anew file start writing
phone.write("name, contactnumber, email\n")
phone = open("contact.txt", "a")   #here we use the append function
phone.write("Nitya Jain, 123456765, jainnitya@gmail.com\n")
phone.write("hathibhai, 9876543210, rahul@gmail.com\n")
phone.write("jethlal, 9123456780, aman@gmail.com\n")
phone.write("abdul, 9988776655, priya@gmail.com\n")

phone = open("contact.txt", "r")#read ka use kara ha
data = phone.readlines()
phone.close()
phone = open("contact.txt", "w")
for line in data:
    if "Nitya" in line:
        phone.write("Nitya, 1111111111, nitya@gmail.com\n")  # updated
    else:
        phone.write(line)
phone = open("contact.txt", "r")
print(phone.read())
phone.close()
print(phone)