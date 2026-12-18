# from openai import genai

# # pip install genai
# # if you saved the key under a different environment variable name, you can do something like 


from google import genai

client = genai.Client(api_key="Enter your Gemini API key here")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is coding?"
)
print(response.text)