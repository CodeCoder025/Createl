# Createl 🛠️📐🤖

## Overview

Createl is an AI-powered parametric CAD system that transforms natural-language product descriptions into structured, executable 3D models in Autodesk Fusion 360. It uses a multi-agent pipeline to plan component geometry, generate feature-based designs, and iteratively validate and rectify models for geometric and mechanical feasibility, aiming to automate the transition from conceptual designs to functional CAD assemblies. Createl is best suited for geometric designs or simple mechanical designs.

## Demo Products

Snowman ($0.36USD Credit Cost)\
![3D Model of a Snowman Made by Createl](Assets/createl_snowman.JPG)

## Installation and Setup

1. Install Python dependencies. Run on Powershell:\
   `pip install python-dotenv pydantic openrouter mcp`

2. Install Autodesk Fusion 360 Personal\
3. Open Fusion 360 and run the shortcut `Crtl + ,`
4. Configure the API settings as shown in the screenshot below\
   ![Fusion 360 API Settings Configurations](Assets/cs1.JPG)
5. If `port 27182` is already in use, select an available port in the API Configuration Settings and update `.mcp.json` accordingly
6. Create a `.env` file and fill up the fields stated in `.env.example`. Ensure that API Key has access to deepseek-v4.1-flash-1017

## Using the Program

1. Open a project file in Fusion 360 in which you want the 3D design to be created
2. If you already have a good description of the product you want in mind, type this out in product_specs.md. It is recommended that you do this to an extremely high level of detail. See an example of this in `product_specs.md`
3. If you only have a general idea of what you want rather than a hyper-detailed description, leave `product_specs.md` blank
4. Run `main.py` through the GUI of your IDE, or run `python main.py` (for the latter ensure that you have this folder as your cwd)
5. If you have left `product_specs.md` blank, a LLM would assist you through the CLI in writing a detailed description of the product

## Workflow & Processes

1. Based on some guiding questions asked by the descriptor agent, a detailed description of the desired product would be written by the descriptor agent.
2. A planner agent would then convert the detailed, natural-language description of the desired product into a structured 3D design plan with parameters from a fixed template.
3. A validator agent would then analyse this structured plan against the original description of the product and decide whether the plan is feasible. If otherwise, it would give structured feedback to the planner agent, and `step 2` would repeat.
4. A 3D modelling agent with access to the Fusion 360 MCP connection would then execute the given plan in Autodesk Fusion 360, exactly as the plan states.
5. A validator agent would then analyse this 3D model relative to the original design plan, based on the correctness of its design. If the design is incorrect or mechanically infeasible, the validator agent would give structured feedback to the modelling agent, which rectifies the plan based on this feedback. `step 5` would then repeat.

## Keywords

- text-to-3D-model
- multi-agent workflow
- autodesk fusion 360
- CAD design
- AI

## Feedback

If you have any feedback on this, please reach out to me at limky42710@gmail.com
