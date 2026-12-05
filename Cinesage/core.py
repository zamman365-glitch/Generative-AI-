from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert information extraction assistant.

        Your task is to analyze the given paragraph and extract
        all useful and relevant information accurately.

        Follow these rules:

        1. Extract information only from the provided text.
        2. Never make up or assume missing information.
        3. If information is unavailable, return null.
        4. Keep actor names and character names separate.
        5. Generate a concise summary in 3-5 sentences.
        6. Return valid JSON only.

        Extract the following:

        - Movie title
        - Release year
        - Release status
        - Director
        - Production company
        - Genres
        - Movie type
        - Main cast
        - Supporting cast
        - Main protagonist
        - Main antagonist
        - Important characters
        - Story setting
        - Source material
        - Main storyline
        - Major events
        - Central conflict
        - Ending
        - Themes
        - Key highlights
        - Quick summary
        - Keywords

        Return the result using this JSON structure:

        {{
            "movie_title": "",
            "release_year": null,
            "release_status": "",
            "director": "",
            "production_company": "",
            "genres": [],
            "movie_type": "",
            "main_cast": [
                {{
                    "actor": "",
                    "character": ""
                }}
            ],
            "supporting_cast": [],
            "main_protagonist": "",
            "main_antagonist": "",
            "important_characters": [],
            "setting": "",
            "source_material": "",
            "main_storyline": "",
            "major_events": [],
            "central_conflict": "",
            "ending": "",
            "themes": [],
            "key_highlights": [],
            "quick_summary": "",
            "keywords": []
        }}
        """
    ),
    (
        "human",
        """
        Extract useful information from the following paragraph:

        {paragraph}
        """
    )
])

para=input("Give your paragraph:")


final_prompt=prompt.invoke(
    {"paragraph" :para }
)

response=model.invoke(final_prompt)

print(response.content)

