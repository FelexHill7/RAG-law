from openai import OpenAI
from config import config

client = OpenAI(
    api_key=config["api-key"],
    base_url="https://api.z.ai/api/coding/paas/v4",
)

def get_response(prompt, client):
    response = client.chat.completions.create(
        model="glm-5.2",
        messages=[
            {"role": "user", "content": prompt},
        ],
        stream=True,
        temperature=0.2,
    )

    ans = ""
    for chunk in response:
        if chunk.choices and chunk.choices[0].delta.content:
            ans += chunk.choices[0].delta.content

    return ans


if __name__ == '__main__':
    docs = (
        "Theft of public or private property, in large amounts, or repeated theft, "
        "burglary, theft with weapons, or pickpocketing, shall be punished with "
        "imprisonment for less than three years, detention, or surveillance, and may "
        "also be fined; for theft involving a huge amount or other serious circumstances, "
        "the punishment is imprisonment for three to ten years, plus a fine; for theft "
        "involving an extremely large amount or particularly serious circumstances, "
        "the punishment is imprisonment for more than ten years or life imprisonment, "
        "plus a fine or confiscation of property."
    )

    q = "What impact does a prior theft record have on being caught stealing again?"
    input_prompt = f"Given these Chinese laws: {docs}\nPlease answer the question: {q}"

    print(get_response(input_prompt, client))