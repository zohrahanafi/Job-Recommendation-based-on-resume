
import os # for environment variables
from dotenv import load_dotenv # to load environment variables from .env file
from apify_client import ApifyClient # Apify SDK for job fetching



load_dotenv() # take environment variables from .env.env file

apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN")) # Initialize Apify client






def fetch_linkedin_jobs(search_query, location =" United States", rows =  60 ):
    """
    Fetch job listings from LinkedIn using the Apify API.
    
        Args:
            search_query (str): The job title or keyword to search for.
            location (str): The location to search in.
            rows (int): The number of job listings to fetch.
            
        Returns:
            list: A list of job listings.
    """
    run_input = {
        "keyword": search_query,
        "location": location,
        "proxy" : {
            "userApifyProxy": True, # Use Apify's proxy service
            "apifyProxyGroups": ["RESIDENTIAL"], # Use the residential proxy group
        }
    }
    run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input)
    jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
    return jobs

