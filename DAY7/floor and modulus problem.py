#buying pen and finding remaining balance amount

##p=7
##t=50
##b=50//7
##print(b)
##r=50%7
##print(r)


#buying pencil and finding remaining balance amount

##pn=2
##t=50
##b=50//2
##print(b)
##r=50%2
##print(r)


#buying pen and pencil at a time and finding the balance amount

amount=int(input())
pen=7
pencil=2
no_pen=amount//7
rem_amount=amount%7
no_pencil=rem_amount//2
last_amount=rem_amount%2
print("No.of Pens Purchased:",no_pen)
print("No.of Pencils Purchased:",no_pencil)
print("Balance Amount Remaining:",last_amount)

