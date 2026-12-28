# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 9
- Student name: NORHASLIN BINTI SHARI
- Matric no: A24CS0149
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1
for test, can u show me how to write the code, only hint
- Date: 28 December 2026 (3:52 PM) 
- Tool: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  
- Purpose: explain and hint
- Prompt: can u explin to me each task and give me hint of the code
- Output: Validation means checking whether the data contains problems without fixing them.

For example:

sample	condition	gene_A	gene_B
S01	Treated	10	20
s01	control	-5	NA
S03	placebo	15	30

There are several problems:

S01 and s01 are duplicate sample IDs after normalisation.
-5 is a negative gene-expression value.
NA is a missing gene-expression value.
Treated needs normalisation.
placebo is an unknown condition.
i use that information and combine with slides code to produce what instruction wants
- Verified by: i ran pytest, read the docs and compared with lecturer slides
- My change: need to change few code so it match with the instruction
- Used in: validate_table def (tables.py)

## Entry 2

- Date: 28 December 2026 (4:16 PM) 
- Tool: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  
- Purpose: explain and hint
- Prompt: for test, can u show me how to write the code, only hint
- Output: 
1. Create a small DataFrame.

Use pd.DataFrame() with:

sample: "s01", "S02"
condition: " Treated ", "control"
gene_A: 10, None

2. Make a copy before cleaning.
original = df.copy(deep=True)

3. Call your cleaning function.
Remember that clean_expression() returns two values:
cleaned, log = clean_expression(df)

4. Compare the original with the copy.
Use:
pd.testing.assert_frame_equal(df, original)

💡 Your challenge: Put these steps together inside a function named test_clean_does_not_modify_input().

Second test:
Call:

cleaned, log = clean_expression(df)

Check the number of rows:

assert len(cleaned) == 2
 

Check the log:

assert log["duplicates_removed"] == 1

💡 Your challenge: Add an assertion checking that the retained gene_A value for S01 is 10.

Third test:
Check the number of invalid rows:

assert log["invalid_removed"] == 2

Check the number of missing values filled:

assert log["missing_filled"] == 1

To check the filled value, you can use:

assert cleaned.loc[1, "gene_A"] == 15

- Verified by: i ran pytest and  read the docs and compared with lecturer slides
- My change: need to change few code so it match with the instruction
- Used in: test_pab09_tables.py



