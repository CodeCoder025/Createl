## I need to make a proper README

Improvements to make to planner agent:

Then:

- write output schema + prompt for model validator
- need to implement rectifier "sublogic" in model_components.py with different inputs and system prompt

Architecture:
Planner --->[Validator1 ---> Rectifier1 (same codefile as planner)] until pass state achieved ---> Modeller ---> [Validator2 ---> Rectifier2 (same codefile as Modeller)] until pass state achieved ---> output file

Note to self: $0.467 spent on openrouter key before snowman
