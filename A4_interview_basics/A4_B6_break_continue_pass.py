r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B6: B6. break, continue, pass

❓ Interview question: What do break, continue and pass do?  ✅ Answer: break
exits the nearest loop immediately. continue skips the rest of the current
iteration and moves to the next one. pass does nothing; it is a placeholder
where Python needs a statement. A loop's else block runs only if the loop
finished without hitting break.

Run:  python A4_B6_break_continue_pass.py

Expected output:
    1
    3
    4
    loop finished without break
"""

for n in range(1, 8):
    if n == 2:
        continue          # skip 2
    if n == 5:
        break             # stop the loop at 5
    if n == 3:
        pass              # placeholder: nothing happens
    print(n)

for n in range(3):
    if n == 10:
        break
else:
    print("loop finished without break")
