import fitz # PyMuPDF
import os # for environment variables
from dotenv import load_dotenv # to load environment variables from .env file
from openai import OpenAI # OpenAI SDK




load_dotenv() # take environment variables from .env.env file
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
client = OpenAI(api_key=OPENAI_API_KEY)






def extract_text_from_pdf(uploaded_file):
    """
    Extract text from a PDF file.
    
        Args:       
            pdf_path (str): Path to the PDF file.
            Returns:
                str: Extracted text from the PDF.
    """
    text = ""
    doc = fitz.open(stream= uploaded_file.read(), filetype="pdf")
    # to loop thought all the pages
    for page in doc:
        text += page.get_text()
    return text


def ask_llm (prompt, max_tokens = 500):
    """
    Ask a question to the LLM and get a response.
    
        Args:
            prompt (str): The question to ask the LLM.
            llm: The LLM instance.
            
        Returns:
            str: The response from the LLM.
    """
    
    response = client.chat.completions.create(
        model="gpt-4o", 
         messages= [
             {"role": "user",  "content": prompt}
         ],
           temperature=0.7, 
           max_tokens=max_tokens
    )
    return response.choices[0].message.content


