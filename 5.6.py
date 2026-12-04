employees = [('Smith', 'Lucy'), ('Jones', 'Janet'), ('Lee', 'Jerry'),
             ('Jackson', 'Peter'), ('Johnson', 'Rick'),
             ('Lewis', 'Terry'), ('Clarke', 'Robin')]
result = list(map(lambda e: f'{e[0].upper()}, {e[1]}', employees))
for employee in result:
    print(employee)
