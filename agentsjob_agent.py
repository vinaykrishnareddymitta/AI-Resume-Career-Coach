from model import ask_ai



def match_jobs(resume):


    prompt=f"""

Analyze resume.


Suggest suitable job roles.

Give:

Match percentage
Reason


Resume:

{resume}


"""


    return ask_ai(prompt)