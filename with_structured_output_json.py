from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-pro')

# schema
json_schema = {
    "title": "Review",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "Write down all the key themes discussed in the review in a list"
        },
        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos","neg"],
            "description": "Return sentiment of the review either negative, positive or neutral"
        },
        "pros": {
            "type": ["array","null"],
            "items": {
                "type": "string"
            },
            "description": "Write down all the pros inside a list"
        },
        "cons": {
            "type": ["array","null"],
            "items": {
                "type": "string"
            },
            "description": "Write down all the cons inside a list"
        }
    },
    "required": ["key_themes","summary","sentiment"]
}

structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke("""The Samsung Galaxy S23 is a flagship smartphone released in 2023. It features a 6.1-inch Dynamic AMOLED 2X display with a 120Hz refresh rate, powered by the Qualcomm Snapdragon 8 Gen 2 processor (custom-optimized for Samsung). The phone comes with up to 8GB RAM and 256GB storage, runs on Android 13 with One UI 5.1, and packs a 50MP triple camera system with excellent low-light performance.

Pros:

Powerful Snapdragon 8 Gen 2 ensures smooth multitasking and gaming.

Compact and premium design with Gorilla Glass Victus 2 protection.

Excellent camera system with great night photography.

Bright and sharp AMOLED display with 120Hz refresh rate.

Long-lasting battery with adaptive power-saving features.

Cons:

Charging speed (25W) is slower compared to competitors.

No expandable storage (no microSD card support).

Compact size may feel small for heavy media consumers.

Price is on the higher side compared to mid-range alternatives.""")

print(result)

