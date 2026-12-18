# a multi-turn loop in cli: keep going until the user explicitly stops
# memory across turns using interaction API
# trace the tokens, print the input and output tokens for each turn
# temperature check

from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

# storing the id of previous conversations-
prev_id = None

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in ("exit" , "quit"):
        break
    interaction = client.interactions.create(
        model="gemini-helium",
        input= user_input,
        previous_interaction_id=prev_id,
    )
    prev_id = interaction.id
    print(interaction.output_text)
    print(interaction.usage.total_input_tokens)
    print(interaction.usage.total_thought_tokens)
    print(interaction.usage.total_output_tokens)
