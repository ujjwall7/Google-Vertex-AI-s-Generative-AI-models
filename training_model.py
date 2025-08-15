import os
from google import genai
from google.genai import types  # ✅ MISSING IMPORT FIXED

def send_prompt(prompt_text: str):
    # ✅ Set path to your service account key
    key_path = os.path.join(os.getcwd(), "neon-gist-447007-b4-2fe8667bac6e.json")
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

    # ✅ Initialize Vertex AI client
    client = genai.Client(
        vertexai=True,
        project="252770198538",
        location="us-central1",
    )

    # ✅ Replace with your actual endpoint
    model = "projects/252770198538/locations/us-central1/endpoints/3531810568811839488"

    # ✅ Prepare input
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt_text)]
        )
    ]

    # ✅ Config
    generate_content_config = types.GenerateContentConfig(
        temperature=1,
        top_p=1,
        seed=0,
        max_output_tokens=2048,
        safety_settings=[
            types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="OFF"),
        ],
        thinking_config=types.ThinkingConfig(thinking_budget=-1),
    )

    # ✅ Print streamed response
    print("Response:")
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

# ✅ Run script
if __name__ == "__main__":
    prompt = input("Enter your prompt: ")
    send_prompt(prompt)
