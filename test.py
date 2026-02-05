from google import genai

client = genai.Client(api_key="AIzaSyCykn0zliW-gbpb9fLGTMrfNKZxgikoB_o")

models = client.models.list()

for m in models:
    print(m.name)
