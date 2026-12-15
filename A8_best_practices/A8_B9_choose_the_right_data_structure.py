r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B9: B9. Choose the right data structure

✅ Best practice: pick the structure that matches the job. A set or dict finds
items in constant time; a list has to scan every item. Use collections.Counter
to count, defaultdict to group and deque for queues.  The right choice often
makes code both shorter and faster.

Run:  python A8_B9_choose_the_right_data_structure.py

Expected output:
    True False
    [('to', 2), ('be', 2)]
    {2: ['to', 'be', 'or', 'to', 'be', 'is'], 3: ['not', 'the'], 4: ['that'], 8: ['question']}
    job1 then ['job2', 'job3']
    ['be', 'is', 'not', 'or', 'question', 'that', 'the', 'to']
"""

from collections import Counter, defaultdict, deque

allowed = {"read", "write", "delete"}          # set: fast membership test
print("write" in allowed, "admin" in allowed)

words = "to be or not to be that is the question".split()
print(Counter(words).most_common(2))           # count without a manual dict

by_length = defaultdict(list)                  # group without checking for keys
for word in words:
    by_length[len(word)].append(word)
print(dict(by_length))

queue = deque(["job1", "job2", "job3"])        # fast pops from the left end
print(queue.popleft(), "then", list(queue))

unique_sorted = sorted(set(words))             # remove duplicates, then sort
print(unique_sorted)
