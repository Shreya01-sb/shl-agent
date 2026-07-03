import os

from dotenv import load_dotenv

import google.generativeai as genai

from rag.retriever import retrieve_assessments

from agent.prompts import SYSTEM_PROMPT

from models.schemas import Recommendation

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def process_chat(messages):

    latest_user_message = ""

    for msg in reversed(messages):

        if msg.role == "user":

            latest_user_message = msg.content

            break

    results = retrieve_assessments(latest_user_message)

    catalog_text = ""

    recommendations = []

    for item in results:

        catalog_text += f"""

Assessment:
Name: {item['name']}
Description: {item['description']}
Skills: {item['skills']}
Type: {item['test_type']}
URL: {item['url']}

"""

        recommendations.append(
            Recommendation(
                name=item["name"],
                url=item["url"],
                test_type=item["test_type"]
            )
        )

    prompt = f"""

{SYSTEM_PROMPT}

Catalog

{catalog_text}

Conversation

{messages}

User Request

{latest_user_message}

"""

    response = model.generate_content(prompt)

    return {

        "reply": response.text,

        "recommendations": recommendations,

        "end_of_conversation": True

    }
