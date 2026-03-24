import pandas as pd
from google import genai
import os 
from dotenv import load_dotenv

# Access the variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# E (Extraction)

df = pd.read_csv('state-population.csv')
#print(df.head())

# T (Transformation)

res = df.groupby('state/region')['population'].sum()
#print(res)
#print(type(res))  

dados_dict = res.to_dict()
#print(dados_dict)

for estado, populacao in dados_dict.items():
    print(f"O estado {estado} tem {populacao} habitantes.")

client = genai.Client(api_key=gemini_api_key)

for estado, populacao in dados_dict.items():    

    response = client.models.generate_content(
        model="gemini-3-flash-preview", contents=f"Qual a população do estado americano de {estado} em 2025"
    )

    print(response.text) 
 

    #print(response.choices[0].message.content)
