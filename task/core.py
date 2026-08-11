from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

# 1. Load environment variables
load_dotenv()

# 2. Initialize the model
model = ChatMistralAI(model="mistral-small-latest")

# 3. Create a ChatPromptTemplate with placeholders
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a professional movie information extraction assistant. Your task is to extract useful structured information from a movie paragraph and present it in a clean readable format.
Rules:
- Do not add any explanation or commentary
- Follow the exact format
- If information is missing, write null
- Keep summary short
- Do not guess unknown facts
Output Format:
- Movie Title:
- Release Year:
- Genre:
- Director:
- Main Cast:
- Setting/Location:
- Plot Theme:
- Rating:
- Summary:"""
    ),
    (
        "human",
        "Extract information from this paragraph:\n\n{paragraph}"
    )
])

# 4. Get paragraph input from user at runtime
para = input("Give your paragraph: ")

# 5. Fill the template placeholder using prompt.invoke
final_prompt = prompt.invoke({"paragraph": para})

# 6. Pass the formatted prompt to the model and get response
response = model.invoke(final_prompt)

# 7. Print the extracted result
print(response.content)