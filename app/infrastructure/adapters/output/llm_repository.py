from app.domain.ports.LLM_port import LLMPort
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
load_dotenv()

client=AsyncOpenAI()

class LLMRepository(LLMPort):

    def __init__(self):
        self.model="gpt-4o-mini"

    async def structured(self, prompt, schema):
        try:
            response=await client.responses.create(
                model=self.model,
                input=prompt,
                text_format=schema
            )
            return response.output_parsed
        except Exception as e:
            return f"Error en es structured {e}"    

    async def structured_with_image(self, prompt, image, schema, media_type = "image/jpeg"):
        return await super().structured_with_image(prompt, image, schema, media_type)

    async def generate_text(self, propmt):
        response= await client.responses.create(
            model=self.model,
            input=propmt
        )
        return response.output_text
    
        