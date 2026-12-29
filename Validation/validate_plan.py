import json
from openrouter import OpenRouter
from pathlib import Path
from Validation.validate_plan_schema import PlanValidatorSchema

def validate_plan(design_plan, validation_logs, api_key):
    client = OpenRouter(api_key=api_key, server_url = "https://openrouter.ai/api/v1")
    prompt = Path("Agent_Prompts/component_validator.md").read_text(encoding="utf-8")
    product_description = Path("product_specs.md").read_text(encoding="utf-8")

    messages = [{"role":"system","content":prompt},
                {"role":"system","content":str(validation_logs)},
                {"role":"user","content":"Product Description: %s \n\n\n Design Plan: %s"%(product_description, design_plan)}]
    
    schema = PlanValidatorSchema.model_json_schema()

    try:
        chat = client.chat.send(
        model="deepseek/deepseek-v4.1-flash-1017",
        messages=messages,
        tools= [{"type":"function",
                 "function":{
                     "name":"return_validation",
                     "description":"Returns the result of the plan validation",
                     "parameters":schema
                 }}],
        tool_choice="required"
    )
    except:
        chat = client.chat.send(
                model="deepseek/deepseek-v4.1-flash-1017",
                messages=messages,
                tools= [{"type":"function",
                         "function":{
                             "name":"return_validation",
                             "description":"Returns the result of the plan validation",
                             "parameters":schema
                         }}],
                tool_choice="required"
            )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("Plan Validation Agent Failed to Return with Tool Call!")
    else:
        if chat.choices[0].message.tool_calls is None or len(chat.choices[0].message.tool_calls) == 0:
            raise RuntimeError("Plan Validation Agent Failed to Return with Tool Call!")
        else:
            tool_call = chat.choices[0].message.tool_calls[0]
            output = tool_call.function.arguments
            return output
                
            