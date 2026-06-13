from model import ask_ai



def roadmap(gaps):


    prompt=f"""

Create learning roadmap.


Based on:

{gaps}


Give:

30 day plan

Projects

Skills


"""


    return ask_ai(prompt)