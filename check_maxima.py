import os
import re
import requests

directory = '.'

for filename in os.listdir(directory):
    if re.match(r'A\d{6}\.wxm$', filename):
        seq_id = filename[:-4]
        url = f"https://oeis.org/{seq_id}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                content = response.text
                # Find (Maxima) section
                match = re.search(r'\(Maxima\)(.*?)(?=\([A-Z][a-z]*\))', content, re.DOTALL)
                if match:
                    maxima_code = match.group(1).strip()
                    # Remove HTML tags
                    maxima_code = re.sub(r'<[^>]+>', '', maxima_code).strip()
                    # Clean extra spaces
                    maxima_code = re.sub(r'\s+', ' ', maxima_code).strip()
                    # Check if it's not empty and doesn't contain other language indicators
                    if maxima_code and not re.search(r'\(PARI\)|\(GAP\)|\(SageMath\)|\(Mathematica\)', maxima_code, re.IGNORECASE):
                        # Now, get code from file
                        with open(filename, 'r') as f:
                            file_content = f.read()
                        start_input = file_content.find('/* [wxMaxima: input   start ] */')
                        end_input = file_content.find('/* [wxMaxima: input   end   ] */')
                        if start_input != -1 and end_input != -1:
                            code_in_file = file_content[start_input + len('/* [wxMaxima: input   start ] */'):end_input].strip()
                            # Remove the oeis comment
                            lines = code_in_file.split('\n')
                            code_lines = [line for line in lines if not line.strip().startswith('/* oeis.org/')]
                            code_in_file_clean = '\n'.join(code_lines).strip()
                            # Clean file code similarly
                            code_in_file_clean = re.sub(r'\s+', ' ', code_in_file_clean).strip()
                            # Compare
                            if code_in_file_clean != maxima_code and maxima_code:
                                print(f"Updating {seq_id}")
                                # Replace the code
                                # Find the position after the comment
                                lines = file_content.split('\n')
                                comment_index = None
                                for i, line in enumerate(lines):
                                    if '/* oeis.org/' in line:
                                        comment_index = i
                                        break
                                if comment_index is not None:
                                    # Replace from comment_index + 1 to end_input line
                                    end_line_index = None
                                    for i, line in enumerate(lines):
                                        if '/* [wxMaxima: input   end   ] */' in line:
                                            end_line_index = i
                                            break
                                    if end_line_index:
                                        # Replace lines from comment_index + 1 to end_line_index - 1
                                        new_lines = lines[:comment_index + 1] + [maxima_code] + lines[end_line_index:]
                                        new_content = '\n'.join(new_lines)
                                        with open(filename, 'w') as f:
                                            f.write(new_content)
                    else:
                        print(f"No valid Maxima code for {seq_id}")
                else:
                    print(f"No Maxima section for {seq_id}")
        except Exception as e:
            print(f"Error for {seq_id}: {e}")

print("Update completed.")