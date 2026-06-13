from fastapi import FastAPI,UploadFile,File


from resume_parser import read_resume


from agents.ats_agent import ats_score
from agents.skill_agent import skill_gap
from agents.job_agent import match_jobs
from agents.roadmap_agent import roadmap



app=FastAPI()



@app.post("/analyze")


async def analyze(

file:UploadFile=File(...),

role:str="Software Engineer"

):


    path="resumes/"+file.filename


    with open(path,"wb") as f:

        f.write(
        await file.read()
        )



    resume=read_resume(path)


    skills=skill_gap(
    resume,
    role
    )



    return {


    "ATS Score":

    ats_score(resume),


    "Skill Gap":

    skills,


    "Job Matches":

    match_jobs(resume),


    "Learning Roadmap":

    roadmap(skills)


    }