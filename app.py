import streamlit as st
from src.helper import extract_text_from_pdf, ask_llm

from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs

st.set_page_config(page_title ="Job Recommender", layout="wide")
st.title("AI Job Recommender")
st.markdown("Upload your resume and get job recommendations based on your skills and experience from LinkedIn and Naukri.")
uploadded_file = st.file_uploader("Upload your resume (PDF format)", type=["pdf"])
if uploadded_file:
    with st.spinner("Extracting text from your resume ..."):
        resume_text = extract_text_from_pdf(uploadded_file)

    with st.spinner (f"Summerizing your resume ..."):
        summary = ask_llm(f"Summerize this resume highlighting the skills,  education, and exerience \n {resume_text}", max_tokens=500)
    
    with st.spinner (f"Finding Skill Gaps ..."):
        gaps = ask_llm(f"Analyze this resume and identify any missing or underrepresented skills, certifications, and experiences that could enhance the candidate’s competitiveness for better job opportunities. Provide detailed suggestions tailored to relevant industries or career paths. \n\n {resume_text}", max_tokens=400)

    with st.spinner ("Creating Future Roadmap ..."):
        roadmap = ask_llm(f"Based on this resume, suggest a strategic career development roadmap to enhance the individual’s future prospects. Include recommendations for in-demand skills to learn, relevant certifications to pursue, and ways to gain valuable industry exposure or experience. Tailor the guidance to align with the candidate’s background and potential career goals.) \n\n {resume_text}", max_tokens=500)

    # Display nicely formatted results
    st.markdown("---")
    st.header("Resume Summary")
    st.markdown(f"<div style='background-color: #f0f0f0; padding: 10px; border-radius: 5px;'>{summary}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.header("Skills Gaps and Missing Areas for Improvement")
    st.markdown(f"<div style='background-color: #f0f0f0; padding: 10px; border-radius: 5px;'>{gaps}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.header("Future Roadmap & Preparation Strategy for Better Job Opportunities ")
    st.markdown(f"<div style='background-color: #f0f0f0; padding: 10px; border-radius: 5px;'>{roadmap}</div>", unsafe_allow_html=True)

    st.success("Analysis Completed successfully!")


    #fetch jobs recommendations
    if st.button("Get Job Recommendations"):
        with st.spinner("Fetching jobs recommendaions from LinkedIn and Naukri ..."):
            keywords= ask_llm(
                f"Based on this resume summary, suggest the top 3 most suitable job titles—appropriately prefixed with Junior, Mid-Level, or Senior depending on the candidate’s experience. Also, provide the most relevant job search keywords. Return a single comma-separated list only, with no explanation \n\n : {summary}",
                max_tokens=100
            )
            search_keywords_clean = keywords.replace("\n", "").strip()
        
        st.success(f"Extracted Job Keywords: {search_keywords_clean}")


        with st.spinner("Fetching LinkedIn jobs ..."):
            linkedin_jobs = fetch_linkedin_jobs(search_query=search_keywords_clean, location="United States", rows=60)
        
        st.markdown("---")
        st.header("Job Recommendations from LinkedIn")
        if linkedin_jobs:
            for job in linkedin_jobs:
                st.markdown(f"**{job.get('title')}** at *{job.get('companyName')}*")
                st.markdown(f"Location: {job.get('location')}")
                st.markdown(f"[View Job]({job.get('link')})")
                st.markdown("---")
        else:
            st.warning("No inkedIn jobs found.")
        
        

    
