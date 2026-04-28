import os

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def generate_car_names():
    if not os.getenv("GOOGLE_API_KEY"):
        return "Missing GOOGLE_API_KEY in .env"

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.9)
    response = llm.invoke("Generate 10 unique car names.")
    return response.content

if __name__ == "__main__":
    print(generate_car_names())
