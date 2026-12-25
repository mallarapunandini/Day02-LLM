# DAY 5 - Structured Output in LangChain

## 1. What I Learned
- Understood structured output in Generative AI.
- Learned how to use Pydantic BaseModel and Field.
- Learned LangChain's `with_structured_output()` method.
- Understood how to validate AI-generated data.

## 2. What I Built
Created a StudyBuddy application with two features:

**Flashcard Generator**
- Generates 5 flashcards for a given topic.
- Each flashcard contains a question and answer.

**Quiz Generator**
- Generates 3 multiple-choice questions.
- Each question has 4 options.
- Checks the user's answers.
- Calculates the final score.

## 3. Technologies Used
- Python
- LangChain
- Pydantic
- Groq LLM

## 4. Files Created
- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `test_day05.py`
- `daily/day05.md`

## 5. Outcome
Successfully implemented structured AI outputs and an interactive terminal-based quiz in StudyBuddy.