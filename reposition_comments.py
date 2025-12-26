import os
import re

directory = '.'

for filename in os.listdir(directory):
    if re.match(r'A\d{6}\.wxm$', filename):
        with open(filename, 'r') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        # Remove any existing oeis.org comments
        lines = [line for line in lines if not (line.startswith('/* oeis.org/') and line.endswith(' */')) and not (line.startswith('(* oeis.org/') and line.endswith(' *)'))]
        
        # Find the input start line
        input_start_index = None
        for i, line in enumerate(lines):
            if line.strip() == '/* [wxMaxima: input   start ] */':
                input_start_index = i
                break
        
        if input_start_index is not None:
            seq_id = filename[:-4]  # remove .wxm
            comment = f'/* oeis.org/{seq_id} */'
            
            # Insert the comment after input start
            lines.insert(input_start_index + 1, comment)
        
        new_content = '\n'.join(lines)
        
        with open(filename, 'w') as f:
            f.write(new_content)

print("Comments repositioned to after input start in all appropriate files.")