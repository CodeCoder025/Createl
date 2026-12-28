# Createl 🛠️📐🤖

## Overview

Createl is an AI-powered parametric CAD system that transforms natural-language product descriptions into structured, executable 3D models in Autodesk Fusion 360. It uses a multi-agent pipeline to plan component geometry, generate feature-based designs, and iteratively validate and rectify models for geometric and mechanical feasibility, aiming to automate the transition from conceptual designs to functional CAD assemblies. Createl is best suited for geometric designs or simple mechanical designs.

## Demo Products

[insert image of snowman here]

## Installation and Setup

1. Install Python dependencies. Run on Powershell:\
   `pip install python-dotenv pydantic openrouter mcp`

2. Install Autodesk Fusion 360 Personal\
3. Open Fusion 360 and run the shortcut `Crtl + ,`
4. Configure the API settings as shown in the screenshot below\
   ![Fusion 360 API Settings Configurations](Assets/cs1.JPG)
5. If `port 27182` is already in use, select an available port in the API Configuration Settings and update `.mcp.json` accordingly
6. Create a `.env` file and fill up the fields stated in `.env.example`. Ensure that API Key has access to deepseek-v4.1-flash-1017
7. Open a project file in Fusion 360 in which you want the 3D design to be created
8. Run `main.py` through the GUI of your IDE, or run `python main.py` (for the latter ensure that you have this folder as your cwd)

## Keywords

- text-to-3D-model
- multi-agent workflow
- autodesk fusion 360
- CAD design
- AI
