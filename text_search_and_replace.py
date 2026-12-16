from pathlib import Path
import re

here = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
file_path = here / 'MasterPython_CodeAndData/textSearchReplace/captions_text.vtt'

content = ''
with open(file_path, 'r',) as input_file:
  for line in input_file:
    if line.strip() and not re.search(r'\d|[A-Z]{2}', line):
        content += line

with open('filtered_content.txt', 'w') as output_file:
  for word in content.split():
    if len(word) == 4 and not word[-1] == '.':
       output_file.write(word[0] + '***' + ' ')
    elif len(word) == 5 and  word[-1] == '.':
      output_file.write(word[0] + '***' + '. ')
    else:
       output_file.write(word + ' ')


