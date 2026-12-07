chocolate = int(input("No of Chocolates:"))
students = int(input("No of student:"))

chocolates_distributed = chocolate // students
rem_chocolates = chocolate % chocolates_distributed
print("Chocolates distributed for each student:",chocolates_distributed)
print("Remaining chocolates:",rem_chocolates)
