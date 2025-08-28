from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    company_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None


class ReadContacts(BaseModel):
    company_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None


class ReadEmployees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    activity_type: Optional[str]=None
    activity_date: Optional[Any]=None


class ReadActivities(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    activity_type: Optional[str]=None
    activity_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None


class ReadOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class OpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    quoted_price: Optional[float]=None


class ReadOpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    quoted_price: Optional[float]=None
    class Config:
        from_attributes = True




class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    company_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    activity_type: Optional[str]=None
    activity_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesActivityId(BaseModel):
    activity_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    description: Optional[str]=None
    activity_type: Optional[str]=None
    activity_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostOpportunityProducts(BaseModel):
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    quoted_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOpportunityProductsOpportunityProductId(BaseModel):
    opportunity_product_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    quoted_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    general_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_titles: Optional[str]=None
    email: Optional[str]=None
    sja: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True

