START = 50

with open('helper_files/day1.txt') as file:
    code_lines = [line.rstrip() for line in file]
numeric_code_line = []
for  item in code_lines:
    if item.startswith("L"):
        numeric_code_line.append(-1*int(item[1:]))
    else:
         numeric_code_line.append(int(item[1:]))

password_counter  = 0 
running_sum = START
for x in numeric_code_line:
    running_sum = (running_sum + x) % 100
    
    if running_sum == 0:
        password_counter += 1 
print(password_counter)