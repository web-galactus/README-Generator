from dotenv import load_dotenv
import os
from google import genai
import json
load_dotenv()

client = genai.Client(
    api_key=os.getenv("api"))



def get_readme(name,tech_stack,key_features):
    try:
         interaction = client.interactions.create(
         model="gemini-3.6-flash",
         input=f"""i will pass you three things tech stack,project title and key feature of the project and you should provide a generated readme file content for github for that particular project give ans in json only
         project title: {name}, tech stack: {tech_stack}, key_features:{key_features}""")
         data = json.loads(interaction.output_text)
       
        #  print(data['readme'])
         return(data['readme'])  
    except Exception as e:
         return(f"{e}: Invalid  techstack/features please try gain")
          
# get_readme("python_game","python","fun")