import os
from dotenv import load_dotenv
import sys
import json
print(sys.path)
sys.path.append("C:/Users/User/Createl/Planning")
from Planning.generate_component_specs import generate_component_specs


load_dotenv()
api_key = os.getenv("HackClub_Key")

if __name__ == "__main__":
    if api_key is not None:
        print("API Key Retrieved")
    else:
        raise ValueError("Unable to Retrieve API key!")
    
    generate_component_specs(api_key.strip())

    design_plan = json.load("C:/Users/User/Createl/component_descriptions.json")

    