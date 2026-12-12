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
- Prompt: can u check if there any issue with the code 
- Output: Change 1: skiprows=1 → skip_header=1

Since you're using np.genfromtxt(), the appropriate parameter is skip_header, not skiprows.

Without this change, your code will raise a TypeError.

Change 2: Removed unnecessary spaces

This improves readability and follows Python formatting conventions.
- Verified by: i ran pytest, compared with data, try run in arrays.py file first and check if the output match with the real answer i trace
- My change: i follow what ai suggest and then rerun pytest to get all passed
- Used in: test_lab08_arrays.py and arrays.py



