from MCP_Client.mcp_connection import FusionMCP
from openrouter import OpenRouter
from pathlib import Path
import sys
sys.path.append("C:\\Users\\User\\Createl\\Validation")
from Validation.validate_model_schema import ModelValidatorSchema

async def validate_model(api_key, messages):
    async with FusionMCP() as fusion:
        output = await fusion.session.list_tools()
        tools_allowed = []
        for data in output:
            if data[0] == "tools":
                raw_tools = data[1]
            else:
                pass
        for tool in raw_tools:
            if tool.name == "fusion_mcp_electronics_read" or tool.name == "fusion_mcp_read":
                tools_allowed.append({"type":"function",
                                      "function":{
                                          "name":tool.name,
                                          "description":tool.description,
                                          "parameters":tool.input_schema
                                      }})
            else:
                continue

        schema = ModelValidatorSchema.model_json_schema()
        tools_allowed.append({"type":"function",
                              "function":{
                                  "name":"return_feedback",
                                  "description":"ends job and returns validation feedback to modelling agent. Call only when complete",
                                  "parameters":schema
                              }})
        
        client = OpenRouter(api_key=api_key, server_url = "https://openrouter.ai/api/v1")

        while True:
            try:
                chat = client.chat.send(model="deepseek/deepseek-v4.1-flash-1017",
                                        messages=messages,
                                        tools= tools_allowed,
                                        tool_choice="required")
            except:
                chat = client.chat.send(model="deepseek/deepseek-v4.1-flash-1017",
                                                        messages=messages,
                                                        tools= tools_allowed,
                                                        tool_choice="required")

            response = chat.choices[0].message

            for tool in response.tool_calls:
                if tool.function.name == "return_feedback":
                    validation_feedback = tool.function.arguments
                    return validation_feedback
                else:
                    result = await fusion.session.call_tool(tool.function.name, arguments = tool.function.arguments)
                    messages.append({"role":"assistant","content":chat.choices[0].message.content})
                    messages.append({"role":"tool", "tool_call_id":tool.id, "content":result})
                


        

