import json
from openrouter import OpenRouter
from pathlib import Path
#need to enforce hard rule that sections of the json not flagged out as problematic cannot be edited!
#agent flags out what is wrong in terms of json hierrarchy, and gives a natural-language description of how it can be rectified
#for something missing, agent can point out in natural language but with a high level of detail such that the planner agent can rectify the plan accordingly
#need to allow rectification agent (not suggestor agent) to insert / delete parts too!

def validate_plan(design_plan, api_key):
    cleint = OpenRouter(api_key=api_key, server_url = "https://ai.hackclub.com/proxy/v1")
    prompt = Path("Agent_Prompts/component_validator.md").read_text(encoding="utf-8")
    product_description = Path("product_specs.md").read_text(encoding="utf-8")

    messages = [{"role":"system","message":prompt},
                {"role":"user","content":"Product Description %s"%product_description},
                {"role":"user","content":"Design Plan %s"%design_plan}]
    