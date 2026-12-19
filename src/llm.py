from google import genai
from dotenv import load_dotenv
import time
import random

load_dotenv()
client = genai.Client()

PRICING = {"gemini-helium": {"input" : 1.50 ,"output" : 7.50} } # USD per 1M tokens

def calculate_cost(model: str, input_tokens: int, output_tokens: int, thought_tokens: int=0) ->float:
    rates = PRICING.get(model)
    if rates is None:
        raise ValueError(f"Unknown model: {model}")
    input_rate = rates["input"]
    output_rate = rates["output"]
    input_cost = (input_tokens / 1_000_000) * input_rate
    output_cost = ((output_tokens + thought_tokens) / 1_000_000) * output_rate
    return input_cost + output_cost

def call_llm(prompt: str, model: str = "gemini-helium" , previous_interaction_id: str | None = None ,max_retries: int = 3, base_delay: float = 1.0):
    start_timer = time.perf_counter()
    for attempt in range(max_retries + 1):
        try:
            interaction = client.interactions.create(
                model=model,
                input= prompt,
                previous_interaction_id=previous_interaction_id

            )
            latency = time.perf_counter() - start_timer
            inp = interaction.usage.total_input_tokens or 0
            outp = interaction.usage.total_output_tokens or 0
            thg = interaction.usage.total_thought_tokens or 0
            total_tokens = inp+outp+thg
            cost = calculate_cost(model ,inp, outp , thg)
            print(f"Total cost: {cost}, Total tokens: {total_tokens} , Latency: {latency:.2f}s")
            return {"text" : interaction.output_text ,"id": interaction.id, "input_tokens": inp, "output_tokens": outp, "thought_tokens": thg, "latency": latency, "cost": cost}
        except Exception as e:
            err = str(e).lower()
            is_retryable = any(code in err for code in ("429", "500", "502", "503", "504", "timeout", "timed out"))
            if not is_retryable or attempt == max_retries:
                raise
            delay = base_delay * (2 ** attempt) + random.uniform(0, 0.5)
            print(f"Attempt {attempt + 1} failed ({e}). Retrying in {delay:.2f}s...")
            time.sleep(delay)


if __name__ == "__main__":
    result = call_llm("Say hi in 5 words.")
    print(result["text"])


    



