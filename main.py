import os
from dotenv import load_dotenv
import sys
import json
from pathlib import Path
print(sys.path)
sys.path.append("C:/Users/User/Createl/Planning")
from Planning.generate_component_specs import generate_component_specs
from Validation.validate_plan import validate_plan

load_dotenv()
api_key = os.getenv("HackClub_Key")

if __name__ == "__main__":
    with open("Agent_Logs/validation_plan_logs.txt", "w") as f:
        f.write("")

    if api_key is not None:
        print("API Key Retrieved")
    else:
        raise ValueError("Unable to Retrieve API key!")

    generate_component_specs(api_key.strip())
    print("Designer Agent Has Finished Running!")

    correction_count = 0
    while True:
        with open("component_descriptions.json","r") as f:
            design_plan = str(json.load(f))

        validation_output = json.loads(validate_plan(design_plan, api_key))

        with open("Agent_Logs/validation_plan_logs.txt", "a") as f:
            f.write(str(validation_output))

        if validation_output["validation_status"] == "pass":
            break
        else:
            correction_count += 1
            rectification_rules = Path("Agent_Prompts/component_rectifier.md").read_text(encoding="utf-8")
            
            rectification_instructions = [{"role":"system","content":rectification_rules},
                                          {"role":"user", "content":"Original Plan: %s"%design_plan},
                                         {"role":"user","content":"Changes Required: %s"%str(validation_output["issues"])}]
            
            generate_component_specs(api_key.strip(), messages = rectification_instructions)
            print("Rectification Agent has Finished Correction No. %s"%correction_count)
