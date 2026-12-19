## I need to make a proper README

Improvements to make to planner agent:

Then:

- model with APIs / MCP
- yet another validation and improvement loop for final 3d model

Architecture:
Planner --->[Validator1 ---> Rectifier1 (same codefile as planner)] until pass state achieved ---> Modeller ---> [Validator2 ---> Rectifier2 (same codefile as Modeller)] until pass state achieved ---> output file

Fixes to bad validation loop:

[PROMPT FIX]

- validation agent may be too permissive (but weigh this against tradeoff of time taken)
