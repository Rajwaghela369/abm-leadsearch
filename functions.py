import os
from dotenv import load_dotenv  
from apify_client import ApifyClient
from models import IndeedJob, IndeedJobs, TargetCompany, JobDetails, InfographicResult
from agno.workflow import StepInput, StepOutput
from agents import infographic_agent, job_details_agent
from textwrap import dedent
from pydantic import BaseModel
import asyncio
from agno.utils.log import logger
import json
load_dotenv()

def indeed_actor(step_input:StepInput)->StepOutput:
# Initialize the pifyClient with your API token
    client = ApifyClient(os.getenv("apify_api_key"))
    args = step_input.input.model_dump()
    # Prepare the Actor input
    run_input = {
        "position": args["position"],
        "country": args["country"],
        "location": args["location"],
        "maxItems": args["maxItems"],
        "parseCompanyDetails": args["parseCompanyDetails"],
        "saveOnlyUniqueItems": args["saveOnlyUniqueItems"],
        "followApplyRedirects": args["followApplyRedirects"],
    }

    # Run the Actor and wait for it to finish
    run = client.actor("hMvNSpz3JnHgl5jkh").call(run_input=run_input)
    data = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():    
        logger.info(item)
        if item.get("companyInfo") != None:
            job = IndeedJob(
                jobTitle=item["positionName"],
                salary=item["salary"],
                jobType=item["jobType"],
                company=item["company"],
                location=item["location"],
                postingDateParsed=item["postingDateParsed"],
                description=item["description"],
                companySizeMin=item["companyInfo"]["companySize"]["min"],
                companySizeMax=item["companyInfo"]["companySize"]["max"],
            )
            data.append(job)
        else:
            job = IndeedJob(
                jobTitle=item["positionName"],
                salary=item["salary"],
                jobType=item["jobType"],
                company=item["company"],
                location=item["location"],
                postingDateParsed=item["postingDateParsed"],
                description=item["description"],
                companySizeMin=None,
                companySizeMax=None,
            )
            data.append(job)
    jobs = IndeedJobs(jobs=data)
    return StepOutput(content=jobs)

def search_infographic(step_input:StepInput)->StepOutput:
    jobs_data = step_input.get_step_content(step_name="indeed_job_listing")
    companies = []
    for job in jobs_data.jobs or []:
        company = job.company
        min_size = job.companySizeMin
        max_size = job.companySizeMax
        city = job.location
        logger.info(f"Finding the infographic of the following company: {company}")
        response = infographic_agent.run(input=dedent(f"""Find the infographic of the following company: 
        company name: {company},
        min size: {str(min_size)} if it is none then do web search to find the min size,
        max size: {str(max_size)} if it is none then do web search to find the max size,
        city: {str(city)},
        """))
        logger.info(f"Infographic of the following company: {response.content}")
        companies.append(response.content)
    return StepOutput(content=companies)

def extract_job_details(step_input:StepInput)->StepOutput:
    jobs_data = step_input.get_step_content(step_name="indeed_job_listing")
    job_details = []
    for job in jobs_data.jobs or []:
        job_title = job.jobTitle
        job_type = job.jobType
        job_description = job.description
        job_location = job.location
        job_posting_date = job.postingDateParsed
        salary = job.salary
        company = job.company
        logger.info(dedent(f"""Extracting the details of the following job: {job_title}"""))
        response = job_details_agent.run(input=dedent(f"""
        Extract the details of the job from the following information: 
        job title: {str(job_title)}, 
        job type: {str(job_type)}, 
        job description: {str(job_description)}, 
        job location: {str(job_location)}, 
        job posting date: {str(job_posting_date)}, 
        salary: {str(salary)},
        company: {str(company)}
        """))
        logger.info(f"Job details of the following job: {response.content}")
        job_details.append(response.content)
    return StepOutput(content=job_details)


def company_filtration(step_input:StepInput)->StepOutput:
    infographic_data = step_input.get_step_content(step_name="search_infographic")
    job_details_data = step_input.get_step_content(step_name="extract_job_details")
    
    logger.info(f"Infographic data type: {type(infographic_data)}")
    logger.info(f"Job details data type: {type(job_details_data)}")
    logger.info(f"Infographic count: {len(infographic_data) if isinstance(infographic_data, list) else 'Not a list'}")
    logger.info(f"Job details count: {len(job_details_data) if isinstance(job_details_data, list) else 'Not a list'}")

    target_companies = []
    
    # Ensure we have list data
    if not isinstance(infographic_data, list) or not isinstance(job_details_data, list):
        logger.error("Data is not in expected list format")
        return StepOutput(content=target_companies)
    
    for job_detail in job_details_data:
        # Handle different data formats (dict, JobDetails object, or other)
        job_company = None
        if isinstance(job_detail, dict):
            job_company = job_detail.get('company')
        elif hasattr(job_detail, 'company'):
            job_company = job_detail.company
        else:
            logger.warning(f"Unexpected job_detail format: {type(job_detail)}")
            continue
            
        if not job_company:
            logger.warning(f"No company found in job detail: {job_detail}")
            continue
            
        for infographic in infographic_data:
            # Handle different data formats (dict, InfographicResult object, or other)
            info_company = None
            info_industry = None
            info_min_size = None
            info_max_size = None
            
            if isinstance(infographic, dict):
                info_company = infographic.get('company_name')
                info_industry = infographic.get('industry')
                info_min_size = infographic.get('min_size')
                info_max_size = infographic.get('max_size')
            elif hasattr(infographic, 'company_name'):
                info_company = infographic.company_name
                info_industry = infographic.industry
                info_min_size = infographic.min_size
                info_max_size = infographic.max_size
            else:
                logger.warning(f"Unexpected infographic format: {type(infographic)}")
                continue
            
            if not info_company:
                logger.warning(f"No company_name found in infographic: {infographic}")
                continue
                
            # Match companies and filter out Government industry
            if job_company == info_company:
                if info_industry != "Government":
                    target_company = TargetCompany(
                        company_name=info_company,
                        min_size=info_min_size,
                        max_size=info_max_size,
                        industry=info_industry,
                    )
                    target_companies.append(target_company)
                    logger.info(f"Added target company: {info_company} ({info_industry})")
                else:
                    logger.info(f"Filtered out Government company: {info_company}")
                    
    logger.info(f"Final target companies count: {len(target_companies)}")
    return StepOutput(content=target_companies)

def companySteps(step_input:StepInput)->StepOutput:
    # Import locally to avoid circular import
    from workflow import company_steps
    
    target_companies = step_input.get_step_content(step_name="company_filtration")
    final_result = []
    for company in target_companies:
        result = company_steps.run(input=company)    
        final_result.append(result.content)
    return StepOutput(content=final_result)