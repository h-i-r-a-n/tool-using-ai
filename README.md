# \# My first tool-using AI

# 

# A small Python script where a Gemini model looks up product prices in a local file.

# 

# \## How to run it (Windows Command Prompt)

# 1\. `py -m pip install google-genai`

# 2\. Get an API key from https://aistudio.google.com/apikey

# 3\. `set GEMINI\_API\_KEY=your-key`

# 4\. `py agent.py`

# 

# \## The tool-use loop

# 1\. \*\*Ask:\*\* my script sends the question and a description of `get\_price` to the model.

# 2\. \*\*Decide:\*\* the model chooses whether it needs the tool. It only asks for it and can't run it.

# 3\. \*\*Run:\*\* my code runs `get\_price`, which reads `products.json`.

# 4\. \*\*Return:\*\* my code sends the result back to the model.

# 5\. \*\*Answer:\*\* the model replies in normal language, or asks for the tool again.

# 

# \## Test runs

# 

# \### Product in the file

# ```

# Ask about a product: how much is a mouse?

# \[AI wants] get\_price({'product\_name': 'mouse'})

# \[We return] {'product': 'mouse', 'price\_inr': 699}

# AI: A mouse costs ₹699.

# ```

# 

# \### Product not in the file

# ```

# Ask about a product: how much is a laptop?

# \[AI wants] get\_price({'product\_name': 'laptop'})

# \[We return] {'error': "'laptop' not found", 'available': \['keyboard', 'mouse', 'monitor', 'headphones']}

# AI: A laptop is currently not listed in our shop's inventory.

# (it then listed the available items)

# ```

# 

# \### No tool needed

# ```

# Ask about a product: hi

# AI: Hello! How can I help you today?

# ```

