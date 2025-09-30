from agno.workflow import Workflow, Step, Parallel, Steps
from functions import indeed_actor, search_infographic, extract_job_details, company_filtration, companySteps
from agents import business_details_agent, company_news_agent, company_financials_agent, company_culture_agent, company_values_agent, company_mission_agent, employee_reviews_agent
from models import Input


company_steps = Steps(
    steps=[
    Step(
        name="business_details_agent",
        agent=business_details_agent,
    ),
    Step(
        name="company_news_agent",
        agent=company_news_agent,
    ),
    Step(
        name="company_financials_agent",
        agent=company_financials_agent,
    ),
    Step(
        name="company_culture_agent",
        agent=company_culture_agent,
    ),
    Step(
        name="company_values_agent",
        agent=company_values_agent,
    ),
    Step(
        name="company_mission_agent",
        agent=company_mission_agent,
    ),
    Step(
        name="employee_reviews_agent",
        agent=employee_reviews_agent,
    ),
    ]
)

workflows = Workflow(
    steps=[
        Step(
            name="indeed_job_listing",
            executor=indeed_actor,
        ),
        Step(
            name="search_infographic",
            executor=search_infographic,
        ),
        Step(
            name="extract_job_details",
            executor=extract_job_details,
        ),
        Step(
            name="company_filtration",
            executor=company_filtration,
        ),
        Step(
            name="companySteps",
            executor=companySteps,
        ),
    ]
)

if __name__ == "__main__":
    result = workflows.print_response(
        input=Input(
            position="Process Manager",
            country="DE",
            location="",
            maxItems=2,
            parseCompanyDetails=True,
            saveOnlyUniqueItems=True,
            followApplyRedirects=False
        ),
        stream=True,
        stream_intermediate_steps=True,
    )
    
    