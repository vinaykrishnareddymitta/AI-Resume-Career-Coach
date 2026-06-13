import fitz



def read_resume(path):


    pdf=fitz.open(path)

    text=""


    for page in pdf:

        text+=page.get_text()


    return text