from pathlib import Path
from openai import OpenAI
import json
from openrouter import OpenRouter
from planning_output_schema import DesignerAgentResponse


def generate_component_specs(api_key, messages = None):
    product_specs = Path("product_specs.md").read_text(encoding="utf-8")
    component_specs_agent_prompt = Path("Agent_Prompts/component_planner.md").read_text(encoding="utf-8")
    
    client = OpenRouter(api_key = api_key, server_url = "https://openrouter.ai/api/v1")
    if messages == None:
        messages = [{"role":"system", "content":component_specs_agent_prompt},
                    {"role":"user", "content":product_specs}]

    schema = DesignerAgentResponse.model_json_schema()
    tools = [{"type":"function",
              "function":{
                  "name":"return_components",
                  "description":"Returns the list of components and their descriptions to the user.",
                  "parameters":schema
              }}]

    while True:
        try:
            chat = client.chat.send(
                model = "deepseek/deepseek-v4.1-flash-1017",
                messages = messages,
                tools = tools,
                tool_choice="required"
            )
        except:
            chat = client.chat.send(
                        model = "deepseek/deepseek-v4.1-flash-1017",
                        messages = messages,
                        tools = tools,
                        tool_choice="required"
                    )

        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("No Response Given by Designer Agent!")
        else:
            response = chat.choices[0]
            if response.message.tool_calls is None:
                raise RuntimeError("Designer Agent Failed to Return with Tool Call!")
            else:
                if response.message.tool_calls[0].function.name == "return_components":
                    try:
                        output = json.loads(response.message.tool_calls[0].function.arguments)
                    except:
                        print(response.message.tool_calls[0].function.arguments)
                        output = json.loads(response.message.tool_calls[0].function.arguments)
                    try:
                        with open("component_descriptions.json", "w", encoding = "utf-8") as file:
                            json.dump(output, file, indent = 4)
                    except:
                        with open("component_descriptions.json", "w", encoding = "utf-8") as file:
                                                json.dump(output, file, indent = 4)
                    return output
                else:
                    print(response.message.tool_calls[0].function.name)
                    raise RuntimeError("Designer Agent Called an Unknown Tool")