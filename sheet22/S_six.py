#30/09/26


# **Q1.Weekly Attendance Analysis**

# An institution records the attendance status of a student for **7 consecutive days**. The status is entered as P for Present and A for Absent.

# Write a program to determine the **total number of days the student was present and absent**.


# i = 1
# present = 0
# absent = 0

# while i <= 7:
#     status = input("Enter attendance (P/A): ")

#     if status == "P":
#         present += 1
#     elif status == "A":
#         absent += 1

#     i += 1

# print("Total present days:", present)
# print("Total absent days:", absent)



#Que.2 Factory inspects **10 products**. For each product, enter 1 if it passes inspection and 0 if it fails.

# Determine the **number of products that passed and failed** the inspection.


# passed = 0
# failed = 0
# i = 1

# while i <= 10:
#     n = int(input(f"Enter result of product {i} (1 for pass, 0 for fail): "))

#     if n == 1:
#         passed += 1
#     else:
#         failed += 1

#     i += 1

# print("Products passed:", passed)
# print("Products failed:", failed)





# **Q3. Monthly Savings Analysis**

# A person records the amount saved on **7 different days**.

# Write a program to calculate the **total savings** and determine how many days the savings were **greater than ₹500**.


# i = 1
# total_savings = 0
# count = 0

# while i <= 7:
#     savings = int(input(f"Enter savings for day {i}: ₹"))

#     total_savings += savings

#     if savings > 500:
#         count += 1

#     i += 1

# print("Total savings: ₹", total_savings)
# print("Days with savings greater than ₹500:", count)



# **Q4. Electricity Consumption**
# A household records its electricity consumption for **7 days**.

# Write a program to calculate the **total units consumed** and count how many days the consumption was **more than 10 units**.




# i = 1
# total_units = 0
# count = 0
# while i <= 7:
#     units = int(input(f"enter units consumed on day {i}:"))
#     total_units += units
#     if units > 10:
#         count += 1
#     i += 1
# print("Total units consumed:",total_units)
# print("Days with consumption more than 10 units:",count)







# **Q5. Attendance Eligibility**

# A student has **10 classes**. For every class, enter P for Present and A for Absent.

# Calculate the student’s **attendance percentage** and display whether the student has **75% or more attendance**.

present = 0
i = 1

while i <= 10:
    attendance = input("Enter P for Present or A for Absent: ")

    if attendance.upper() == "P":
        present += 1

    i += 1

percentage = (present / 10) * 100

print("Attendance Percentage:", percentage, "%")

if percentage >= 75:
    print("Student is Eligible")
else:
    print("Student is Not Eligible")

