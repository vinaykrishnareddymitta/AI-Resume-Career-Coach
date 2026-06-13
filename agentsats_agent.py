from model import ask_ai



def ats_score(resume):


    prompt=f"""

You are ATS analyzer.


Analyze resume.


Return:

Score /100

Missing keywords

Formatting problems

Suggestions


Resume:

{resume}


"""


    return ask_ai(prompt)