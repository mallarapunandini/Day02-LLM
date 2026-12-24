
from studybuddy.chains import study_chain

topics = [
    {"level": "college", "topic": "Tokens"},
    {"level": "college", "topic": "Temperature"},
    {"level": "college", "topic": "Context Window"}
]

results = study_chain.batch(topics)

for result in results:
    print("REVISION POINTS:")
    print(result)
    print("-------------------")



