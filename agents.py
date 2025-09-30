from textwrap import dedent
from agno.agent import Agent
from agno.tools.exa import ExaTools
from models import InfographicResult, JobDetails
from agno.models.xai import xAI
from agno.models.openai import OpenAIChat   
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.tools.firecrawl import FirecrawlTools
import os
from dotenv import load_dotenv
load_dotenv()

## API keys
xai_api_key = os.getenv("xai_api_key")
openai_api_key = os.getenv("openai_api_key")

infographic_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Industry Search Agent",
    description="Your aim is to web search the details of the companies details like size, city location, and industry it belongs",
    instructions=dedent("""
    You are an expert in web search to find the following information:
    - Company size
    - City location
    - Industry it belongs

    structure the output according to the following variables:
    {
        "company_name": "Company name",
        "min_size": "Minimum employee size of the company",
        "max_size": "Maximum employee size of the company",
        "city": "City location",
        "industry": "Industry it belongs"
    }
    """),
    tools=[DuckDuckGoTools()],
    output_schema=InfographicResult,
    parse_response=True, 
    use_json_mode=True
)

job_details_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Job Details Agent",
    description="your main aim is to extract the details and structure the give job details",
    instructions=dedent("""
    structure the output according to the following variables:
    {
        "jobTile": "Job title", (given job title)
        "jobType": "Job type", (given job type) [Full Time, Part Time, Contract, Internship]
        "jobDescription": "Job description", (given job description)
        "jobCategory": "Job category", (given job category) [Entry Level, Junior level, Mid Level, Senior Level, Executive Level]
        "jobPostingDate": "Job posting date", (given job posting date)
        "jobLocation": "Job location", (given job location)
        "salary": "Salary", (given salary of the job)
        "requiredSkills": "Required skills", (given required skills) in list format
        "qualifications": "Qualifications", (given required qualifications) in list format
        "responsibilities": "Responsibilities", (given responsibilities of the job) in list format
        "technicalSkills": "Technical skills", (given required technical skills for the job) in list format
        "company": "Company", (given company of the job)
    }
    """),
    output_schema=JobDetails,
    parse_response=True, 
    use_json_mode=True
)

business_details_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Business Details Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the business model of the company.
    it should be detailed summary of the business model of the company in 3 lines
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)

company_news_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Company News Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the current news of the company.
    it should be detailed summary of the news of the company in 3 lines
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
company_financials_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Company Financials Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the financials growth of the company.
    it should be detailed summary of the financials of the company in 3 lines
    use sites related to northdata to get the financials information. 
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
company_culture_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Company Culture Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the culture of the company.
    it should be detailed summary of the culture of the company in 3 lines
    use sites related to kununu and glassdoor to get the culture information. 
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
company_values_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Company Values Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the values of the company.
    it should be detailed summary of the values of the company in 3 lines
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
company_mission_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Company Mission Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the mission of the company.
    it should be detailed summary of the mission of the company in 3 lines
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
employee_reviews_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini", api_key=openai_api_key),
    name="Employee Reviews Agent",
    instructions=dedent(f"""
    your main task is to get information regarding the reviews of the company.
    it should be detailed summary of the reviews of the company in 3 lines
    use sites related to glassdoor and kununu to get the reviews information. 
    """),
    tools=[FirecrawlTools(api_key=os.getenv("firecrawl_api_key"))],
    use_json_mode=True
)
