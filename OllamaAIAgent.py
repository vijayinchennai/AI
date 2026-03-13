import ollama
import sys
print(sys.executable)
client=ollama.Client()

model="llama2"
prompt="Write a automation code for menu press using selenium with Java"
response=client.generate(model,prompt)
print(response)