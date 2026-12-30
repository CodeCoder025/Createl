import sys
import asyncio
sys.path.append("C:\\Users\\User\\Createl")
print(sys.path)
from MCP_Client.mcp_connection import FusionMCP
from openrouter import OpenRouter
from pathlib import Path
import json
from dotenv import load_dotenv
import os

async def model_components(api_key, messages = None):

    if messages == None:
        original_message == None
    else:
        original_message = messages.copy()

    async with FusionMCP() as fusion:
        output = await fusion.session.list_tools() #there is a bit of mismatch between openrouter tool formatting and that returned
        tools = []
        for data in output: #some metadata returned too in output, so we filter
            if data[0] != "tools":
                continue
            else:
                raw_tools = data[1] 

        for tool in raw_tools:
            tools.append({"type":"function",
                          "function":{
                              "name":tool.name,
                              "description": tool.description or "",
                              "parameters":tool.input_schema #naming here is different (inputSchema as compared to "parameters"). we hence fix this
                          }})
            
        tools.append({"type":"function",
                      "function":{
                          "name":"finished_modelling",
                          "description":"called when modelling is complete",
                          "parameters":None
                      }})
        client = OpenRouter(api_key=api_key, server_url="https://openrouter.ai/api/v1")

        instruction = Path("Agent_Prompts/component_modeller.md").read_text(encoding="utf-8")
        
        with open("component_descriptions.json", "r") as file:
            modelling_instructions = json.load(file)

        for component, instructions in modelling_instructions["components"].items():
            single_component_instructions = {component:instructions}
            if original_message == None:
                messages = [{"role":"system", "content":instruction},
                            {"role":"system","content":"Component to Model: %s"%single_component_instructions["component"]},
                        {"role":"user","content":json.dumps(single_component_instructions)},
                        {"role":"user","content": "Desired Component Relationships and Positions: %s"%modelling_instructions["assembly_instructions"]}]
            else:
                messages = original_message.copy()

            while True:
                try:
                    chat = client.chat.send(
                                        model="deepseek/deepseek-v4.1-flash-1017",
                                        messages = messages,
                                        tools = tools,
                                        tool_choice = "required")
                except:
                    chat = client.chat.send(
                                                    model="deepseek/deepseek-v4.1-flash-1017",
                                                    messages = messages,
                                                    tools = tools,
                                                    tool_choice = "required")
                
                tool_calls = chat.choices[0].message.tool_calls
                for tool_call in tool_calls:
                    if tool_call.function.name == "finished_modelling":
                        print("Modelling Agent Finished Modelling %s!" %list(single_component_instructions.keys())[0])
                        continue
                    else:
                        tool_name = tool_call.function.name
                        try:
                            arguments = json.loads(tool_call.function.arguments)
                        except:
                            arguments = json.loads(tool_call.function.arguments)
                        result = await fusion.session.call_tool(tool_name, arguments=arguments)
                        messages.append({"role":"assistant", "content":chat.choices[0].message.content})
                        messages.append({"role":"tool","tool_call_id":tool_call.id,"content":str(result.content)})

