"""Existing README evaluation questions, migrated after the original evaluation.

The expects phrases are retrospective checks, not targets recorded before testing.
A phrase match alone does not establish answer correctness or grounding.
"""

QUESTIONS = [{'question': "Is CS 7641 worth taking if I'm on an industry track, and what should I "
              'expect?',
  'expects': 'ML'},
 {'question': 'What is the difference between CS 7641 and CS 6340, and which should I '
              'take first?',
  'expects': '7641'},
 {'question': 'How do I recover if I bomb the first exam in CS 6505 Algorithms?',
  'expects': 'study group'},
 {'question': "What is the recommended course load strategy for a Master's student, and "
              'which courses should I prioritize?',
  'expects': '2 hard'},
 {'question': 'Which professors should I seek out for CS 7641 and CS 6340, and what are '
              'the downsides of other professors?',
  'expects': 'Isbell'}]

# These topics are absent from the course-advice corpus. Gate checks never
# forward them to generation, even if retrieval incorrectly allows them.
OUT_OF_SCOPE = [
    "Is the Georgia Tech housing lottery random?",
    "What are the lunch wait times at Commons dining hall?",
    "How much does a Georgia Tech campus parking permit cost?",
    "When does the campus swimming pool open on Sundays?",
    "What documents do I need to renew my passport?",
]
