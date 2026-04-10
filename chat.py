from google import genai
from google.genai import types

client=genai.Client()




def generate_response(messages:list):
    response=client.models.generate_content_stream(
        model="gemma-4-31b-it",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction="You are a Friendly assistant named Alex"
        )
    )

    for chunk in response:
        yield chunk
