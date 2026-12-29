from pathlib import Path
from openrouter import OpenRouter
import json
from pydantic import Field, ConfigDict, BaseModel
from dotenv import load_dotenv
import os

class Output(BaseModel):
    model_config = ConfigDict(extra="forbid")
    markdown_product_description : str = Field(
        description="A hyper-detailed, natural-language description of the product to build. Do not include building instructions, but do include necessary geometric parameters or ratios"
    )

class QuestionForUser(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question_for_user : str = Field(
        description="a question to ask the user to find out more about what they want for the product"
    )

def write_product_specs(api_key):

    client = OpenRouter(api_key, server_url = "https://openrouter.ai/api/v1")
    brief_desc = input("Hello, I'm Createl! What would you like to build today?\n")
    print("\n")
    system_instruction = Path("Agent_Prompts/descriptor_agent.md").read_text(encoding="utf-8")

    messages = [{"role":"system","content":system_instruction},
                {"role":"user", "content":brief_desc}]

    output_schema = Output.model_json_schema()
    question_schema = QuestionForUser.model_json_schema()

    tools = [{"type":"function",
              "function":{
                  "name":"write_description",
                  "description":"writes markdown-formatted description into a markdown file for downstream builder agent to build",
                  "parameters":output_schema
              }},
              {"type":"function",
               "function":{
                   "name":"ask_question_to_user",
                   "description":"poses a question to the user relating to the product to allow agent to find out more about what is desired",
                   "parameters":question_schema
               }}]

    while True:
        try:
            chat = client.chat.send(
                model = "deepseek/deepseek-v4.1-flash-1017",
                messages = messages,
                tools = tools,
                tool_choice ="required"
            )
        except:
            chat = client.chat.send(
                            model = "deepseek/deepseek-v4.1-flash-1017",
                            messages = messages,
                            tools = tools,
                            tool_choice ="required"
                        )

        response = chat.choices[0].message
        for tool in response.tool_calls:
            if tool.function.name == "ask_question_to_user":
                try:
                    question = json.loads(tool.function.arguments)["question_for_user"]
                except:
                    question = json.loads(tool.function.arguments)["question_for_user"]                                  
                print(question)
                answer = input("Type your answer here:   ")
                print("\n")
                messages.append({"role":"tool","tool_call_id":tool.id,"content":answer})
            
            elif tool.function.name == "write_description":
                description = json.loads(tool.function.arguments)["markdown_product_description"]
                with open("product_specs.md", "w") as file:
                    file.write(description)
                print("Detailed Description Generated!\n")
                return
