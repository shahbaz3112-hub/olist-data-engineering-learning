from src.ai.llm_client import ask_llm


def general_chat(question):

    prompt = f"""
    You are Olist Business Assistant.

    User Question:
    {question}
    """

    return ask_llm(prompt)