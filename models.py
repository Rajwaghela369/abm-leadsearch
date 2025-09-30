from concurrent.futures import process
from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional
from pydantic import HttpUrl
class Input(BaseModel):
    position: Optional[str] = None
    country: Optional[str] = None
    location: Optional[str] = None
    maxItems: Optional[int] = None
    parseCompanyDetails: Optional[bool] = None
    saveOnlyUniqueItems: Optional[bool] = None
    followApplyRedirects: Optional[bool] = None

class IndeedJob(BaseModel):
    jobTitle: Optional[str] = Field(default=None, description="The title of the job")
    salary: Optional[str] = Field(default=None, description="The salary of the job")
    jobType: Optional[List[str]] = Field(default=None, description="The type of the job")
    company: Optional[str] = Field(default=None, description="The company of the job")
    location: Optional[str] = Field(default=None, description="The location of the job")
    postingDateParsed: Optional[str] = Field(default=None, description="The posting date of the job")
    description: Optional[str] = Field(default=None, description="The description of the job")
    companySizeMin: Optional[int] = Field(default=None, description="The minimum size of the company")
    companySizeMax: Optional[int] = Field(default=None, description="The maximum size of the company")

class IndeedJobs(BaseModel):
    jobs: Optional[List[IndeedJob]] = Field(default=None, description="The jobs")

class InfographicResult(BaseModel):
    company_name: Optional[str] = Field(default=None, description="The name of the company")
    min_size: Optional[int] = Field(default=None, description="The minimum size of the company")
    max_size: Optional[int] = Field(default=None, description="The maximum size of the company")
    city: Optional[str] = Field(default=None, description="The city of the company")
    industry: Optional[str] = Field(default=None, description="The industry of the company")

class JobDetails(BaseModel):
    jobTitle: Optional[str] = Field(default=None, description="The title of the job")
    jobType: Optional[str] = Field(default=None, description="The type of the job [Full Time, Part Time, Contract, Internship]")
    jobDescription: Optional[str] = Field(default=None, description="The description of the job")
    jobCategory: Optional[str] = Field(default=None, description="The category of the job [Entry Level, Junior leve, Mid Level, Senior Level, Executive Level]")
    jobPostingDate: Optional[datetime] = Field(default=None, description="The posting date of the job")
    jobLocation: Optional[str] = Field(default=None, description="The location of the job")
    salary: Optional[str] = Field(default=None, description="The salary of the job")
    requiredSkills: Optional[List[str]] = Field(default=None, description="The required skills of the job")
    qualifications: Optional[List[str]] = Field(default=None, description="The qualifications of the job")
    responsibilities: Optional[List[str]] = Field(default=None, description="The responsibilities of the job")
    technicalSkills: Optional[List[str]] = Field(default=None, description="The technical skills of the job")
    company: Optional[str] = Field(default=None, description="The company of the job")


class TargetCompany(BaseModel):
    company_name: Optional[str] = Field(default=None, description="The name of the company")
    min_size: Optional[int] = Field(default=None, description="The minimum size of the company")
    max_size: Optional[int] = Field(default=None, description="The maximum size of the company")
    industry: Optional[str] = Field(default=None, description="The industry of the company")