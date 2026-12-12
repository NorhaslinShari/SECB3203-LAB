# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 8
- Student name: NORHASLIN BINTI SHARI
- Matric no: A24CS0149
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft Copilot (GPT-5 Chat Model). Accessed 12 December 2026. Available at: https://copilot.microsoft.com/  

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 12 December 2026 (8:47 PM)
- Tool: Microsoft Copilot (GPT-5 Chat Model). Accessed 12 December 2026. Available at: https://copilot.microsoft.com/  
- Purpose: hint, code
- Prompt: which command i should use to read counts_matrix.csv
- Output: Python code
import numpy as np
 
counts = np.loadtxt(
    "data/counts_matrix.csv",
    delimiter=",",
    skiprows=1,
    usecols=range(1, 7)
)
 
print(counts)
- Verified by: i ran pytest, compared with data, try run in arrays.py file first and check if the output match with the real answer i trace
- My change: i follow what ai suggest, which is use load.txt to read csv file
- Used in: test_lab08_arrays.py and arrays.py



