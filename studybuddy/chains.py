

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


llm = get_llm()


# DAY 4: Explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# DAY 4: Revision prompt
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)


# DAY 4: Complete study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# DAY 5: Generate 5 flashcards
def make_flashcards(topic):

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}. "
        "Each flashcard must contain a short question and a clear answer."
    )

    return result


# DAY 5: Generate 3 quiz questions
def make_quiz(topic):

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly 3 beginner-friendly MCQ questions about {topic}. "
        "Each question must have exactly 4 options. "
        "Provide the correct answer index between 0 and 3."
    )

    # Validate correct answer indexes
    for question in result.questions:

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index!")

    return result
