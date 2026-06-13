from model import ask_ai



def skill_gap(resume,role):


    prompt=f"""

Compare resume with role.


Role:
{role}


Find:

Existing skills
Missing skills
Required improvements


Resume:

{resume}


"""


    return ask_ai(prompt)