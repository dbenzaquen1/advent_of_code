START = 50

with open('helper_files/day1.txt') as file:
    code_lines = [line.rstrip() for line in file]

numeric_code_line = []
for item in code_lines:
    if item.startswith("L"):
        numeric_code_line.append(-1 * int(item[1:]))
    else:
        numeric_code_line.append(int(item[1:]))

password_counter = 0 
current_absolute_pos = START

for x in numeric_code_line:
    prev_pos = current_absolute_pos
    current_absolute_pos += x
    

    
    if x > 0:
        passwords_found = (current_absolute_pos // 100) - (prev_pos // 100)
        password_counter += passwords_found
        
    elif x < 0:
        passwords_found = (prev_pos - 1) // 100 - (current_absolute_pos - 1) // 100
        password_counter += passwords_found

print(password_counter)