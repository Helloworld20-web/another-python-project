print("Please enter a character")
letterornot = input()

if letterornot >= 'a' and letterornot <= 'z':
    print("\n" + letterornot + " is an letter.")

elif letterornot >= 'A' and letterornot <= 'Z':
    print("\n" + letterornot + " is an letter.")

else:
    print("\n" + letterornot + " is not an letter!")