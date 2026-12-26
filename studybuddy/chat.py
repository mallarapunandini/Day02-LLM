
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study helper for beginners.

    Rules:
    1. Explain concepts in simple English.
    2. Encourage the learner.
    3. Give examples whenever possible.
    4. Be patient and supportive.
    5. Ask a check-your-understanding question
       at the end of explanations.
    6. Never make the learner feel discouraged.
    """
)

# Create the LLM
llm = get_llm()


def chat(history, user_text):

    # Add system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add user's message
    history.append(HumanMessage(content=user_text))

    # Send complete history to LLM
    reply = llm.invoke(history)

    # Save AI response
    history.append(reply)

    # Keep system message + last 4 messages
    history = [history[0]] + history[1:][-4:]

    return reply.content, history
