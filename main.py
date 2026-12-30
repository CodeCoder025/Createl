import os
from dotenv import load_dotenv
import sys
import json
from pathlib import Path
import asyncio
print(sys.path)
sys.path.append("C:/Users/User/Createl/Planning")
from Planning.generate_component_specs import generate_component_specs
from Validation.validate_plan import validate_plan
from Validation.validate_model import validate_model
from Modelling.model_components import model_components
from descriptor_agent import write_product_specs

load_dotenv()
api_key = os.getenv("OpenRouter_Key")

if __name__ == "__main__":
    with open("Agent_Logs/validation_plan_logs.json", "w") as f:
        f.write("")
    with open("Agent_Logs/validation_model_logs.json", "w") as f:
        f.write("")

    if api_key is not None:
        print("API Key Retrieved")
    else:
        raise ValueError("Unable to Retrieve API key!")

    if Path("product_specs.md").read_text(encoding="utf-8") == "":
        write_product_specs(api_key)
        
    generate_component_specs(api_key.strip())
    print("Designer Agent Has Finished Running!")

    plan_validation_count = 0
    plan_validation_logs = {}
    while True:
        plan_validation_count += 1
        with open("component_descriptions.json","r") as f:
            try:
                design_plan = str(json.load(f))
            except:
                design_plan = str(json.load(f))

        validation_output_json = validate_plan(design_plan, plan_validation_logs, api_key)
        try:
            validation_output = json.loads(validation_output_json)
        except:
            print(validation_output_json)
            plan_validation_count -= 1
            print("Unexpected Occurrence from plan validation agent. Retrying...")
            continue
        plan_validation_logs["validation_feedback_%s"%plan_validation_count] = validation_output

        try:
            with open("Agent_Logs/validation_plan_logs.json", "w", encoding = "utf-8") as f:
                json.dump(plan_validation_logs, f, indent = 4)
        except:
            with open("Agent_Logs/validation_plan_logs.json", "w", encoding = "utf-8") as f:
                json.dump(plan_validation_logs, f, indent = 4)
            
        print("#%s: Plan Validator Agent Returned State %s"%(plan_validation_count, validation_output["validation_status"]))

        if validation_output["validation_status"] != "fail":
            break
        else:
            rectification_rules = Path("Agent_Prompts/component_rectifier.md").read_text(encoding="utf-8")
            
            rectification_instructions = [{"role":"system","content":rectification_rules},
                                          {"role":"user", "content":"Original Plan: %s \n\n\n Changes Required: %s"%(str(validation_output["issues"]),design_plan)}
                                          ]
            
            generate_component_specs(api_key.strip(), messages = rectification_instructions)
            print("#%s: Plan Rectifier Agent Finished Job"%plan_validation_count)
    
    asyncio.run(model_components(api_key))

    model_validation_count = 0
    model_validation_logs = {}
    desired_outcome = Path("product_specs.md").read_text(encoding="utf-8")

    while True:
        model_validation_count += 1
        validator_system_prompt = Path("Agent_Prompts/model_validator.md").read_text(encoding="utf-8")
        validator_messages = [{"role":"system","content":validator_system_prompt},
                              {"role":"system","content":"Validation Feedback History: %s"%str(model_validation_logs)},
                              {"role":"user","content":"Desired Product: %s"%desired_outcome}]

        validation_feedback_json = asyncio.run(validate_model(api_key, validator_messages))
        try:
            validation_feedback = json.loads(validation_feedback_json)
        except:
            print(validation_feedback_json) 
            model_validation_count -= 1
            print("Unexpected Occurrence from plan modellor. Retrying...")
            continue

        if validation_feedback["state"] != "fail":
            break
        else:
            model_validation_logs["validation_feedback_%s"%model_validation_count] = validation_feedback

            try:
                with open("Agent_Logs/validation_model_logs.json", "w", encoding = "utf-8") as file:
                    json.dump(model_validation_logs, file, indent = 4)
                print("#%s: Model Validator Agent Returned State %s"%(model_validation_count, validation_feedback["state"]))
            except:
                with open("Agent_Logs/validation_model_logs.json", "w", encoding = "utf-8") as file:
                    json.dump(model_validation_logs, file, indent = 4)
                print("#%s: Model Validator Agent Returned State %s"%(model_validation_count, validation_feedback["state"]))
            
            rectifier_system_instruction = Path("Agent_Prompts/model_rectifier.md").read_text(encoding="utf-8")
        
            rectifier_messages = [{"role":"system","content":rectifier_system_instruction},
                        {"role":"user","content":"Changes Required: %s"%str(validation_feedback)}]
            
            asyncio.run(model_components(api_key, messages=rectifier_messages))
            print("#%s: Model Rectifier Agent Finished Job"%model_validation_count)

    print("Process Complete!")