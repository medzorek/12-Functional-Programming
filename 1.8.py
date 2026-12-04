initials = lambda name, surname: name[0].upper() + surname[0].upper()

name = input('Enter name: ').strip()
surname = input('Enter surname: ').strip()
if name and surname:
    print(initials(name, surname))
