r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B5: B5. Avoid mutable default arguments

✅ Best practice: never use a list, dict or set as a default argument value.
Python creates the default once, when the function is defined, so every call
shares the same object.  Use None as the default and create a new object
inside the function.

Run:  python A8_B5_avoid_mutable_default_arguments.py

Expected output:
    ['write']
    ['write', 'test']
    ['write']
    ['test']
"""

def add_task_bad(task, tasks=[]):        # BAD: one shared list
    tasks.append(task)
    return tasks

print(add_task_bad("write"))
print(add_task_bad("test"))              # surprise: still has "write"

def add_task(task, tasks=None):          # GOOD
    if tasks is None:
        tasks = []                       # a fresh list on every call
    tasks.append(task)
    return tasks

print(add_task("write"))
print(add_task("test"))
