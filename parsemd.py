import re

with open('Tutorial.md', 'r') as f:
    text = f.read()

output = re.findall("```python(.*?)```", text, re.DOTALL)

code = ''.join(output[:-1])
summary = output[-1]

with open('_code.py', 'w') as f:
    f.write(code)

with open('_code_summary.py', 'w') as f:
    f.write(summary)
