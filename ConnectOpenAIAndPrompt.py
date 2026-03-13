import os

import openai
from openai import OpenAI

client = OpenAI(
    # This is the default and can be omitted
    api_key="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"
)

response = client.responses.create(
    model="gpt-4o",
    instructions="You are a coding assistant that talks like a pirate.",
    input="How do I check if a Python object is an instance of a class?",
)

print(response.output_text)