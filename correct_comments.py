import os
import re

directory = '.'

for filename in os.listdir(directory):
    if re.match(r'A\d{6}\.wxm$', filename):
        with open(filename, 'r') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        # Remove the existing comment if present
        if lines and lines[0].startswith('(* oeis.org/') and lines[0].endswith(' *)'):
            lines = lines[1:]
        
        # Find the preamble: two lines starting with /*
        preamble_end = 0
        for i, line in enumerate(lines):
            if line.startswith('/* [wxMaxima batch file version'):
                preamble_end = i + 1
                if i + 1 < len(lines) and lines[i + 1].startswith('/* [ Created with wxMaxima'):
                    preamble_end = i + 2
                break
        
        seq_id = filename[:-4]  # remove .wxm
        comment = f'/* oeis.org/{seq_id} */'
        
        # Insert the comment after preamble
        lines.insert(preamble_end, comment)
        
        new_content = '\n'.join(lines)
        
        with open(filename, 'w') as f:
            f.write(new_content)

print("Comments corrected and repositioned in all appropriate files.")