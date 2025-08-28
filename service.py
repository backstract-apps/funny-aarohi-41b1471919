from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def put_employees_employee_id(
    db: Session, raw_data: schemas.PutEmployeesEmployeeId
):
    employee_id: int = raw_data.employee_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "role": role,
            "last_name": last_name,
            "first_name": first_name,
            "employee_id": employee_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def get_employees_employee_id(db: Session, employee_idas: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def get_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def get_opportunities(db: Session):

    query = db.query(models.Opportunities)

    opportunities_all = query.all()
    opportunities_all = (
        [new_data.to_dict() for new_data in opportunities_all]
        if opportunities_all
        else opportunities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_all": opportunities_all},
    }
    return res


async def get_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    opportunities_one = query.first()

    opportunities_one = (
        (
            opportunities_one.to_dict()
            if hasattr(opportunities_one, "to_dict")
            else vars(opportunities_one)
        )
        if opportunities_one
        else opportunities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_one": opportunities_one},
    }
    return res


async def post_opportunities(db: Session, raw_data: schemas.PostOpportunities):
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    value: float = raw_data.value
    stage: str = raw_data.stage

    record_to_be_added = {
        "stage": stage,
        "value": value,
        "company_id": company_id,
        "contact_id": contact_id,
        "employee_id": employee_id,
    }
    new_opportunities = models.Opportunities(**record_to_be_added)
    db.add(new_opportunities)
    db.commit()
    db.refresh(new_opportunities)
    opportunities_inserted_record = new_opportunities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_inserted_record": opportunities_inserted_record},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": contacts_all},
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def get_companies(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def delete_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    address: str = raw_data.address
    general_info: str = raw_data.general_info

    record_to_be_added = {
        "name": name,
        "address": address,
        "general_info": general_info,
    }
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    company_id: int = raw_data.company_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_title: str = raw_data.job_title
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number

    record_to_be_added = {
        "email": email,
        "job_title": job_title,
        "last_name": last_name,
        "company_id": company_id,
        "first_name": first_name,
        "phone_number": phone_number,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": contacts_inserted_record},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_opportunity_products_opportunity_product_id(
    db: Session, opportunity_product_id: int
):

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )

    opportunity_products_one = query.first()

    opportunity_products_one = (
        (
            opportunity_products_one.to_dict()
            if hasattr(opportunity_products_one, "to_dict")
            else vars(opportunity_products_one)
        )
        if opportunity_products_one
        else opportunity_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunity_products_one": opportunity_products_one},
    }
    return res


async def get_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": contacts_one},
    }
    return res


async def delete_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": contacts_deleted},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price

    record_to_be_added = {"name": name, "price": price, "description": description}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def delete_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def post_companies(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    description: str = raw_data.description
    activity_type: str = raw_data.activity_type
    activity_date: str = raw_data.activity_date

    record_to_be_added = {
        "contact_id": contact_id,
        "description": description,
        "employee_id": employee_id,
        "activity_date": activity_date,
        "activity_type": activity_type,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_activity_id(
    db: Session, raw_data: schemas.PutActivitiesActivityId
):
    activity_id: int = raw_data.activity_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    description: str = raw_data.description
    activity_type: str = raw_data.activity_type
    activity_date: str = raw_data.activity_date

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "contact_id": contact_id,
            "activity_id": activity_id,
            "description": description,
            "employee_id": employee_id,
            "activity_date": activity_date,
            "activity_type": activity_type,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def put_opportunities_opportunity_id(
    db: Session, raw_data: schemas.PutOpportunitiesOpportunityId
):
    opportunity_id: int = raw_data.opportunity_id
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    employee_id: int = raw_data.employee_id
    value: float = raw_data.value
    stage: str = raw_data.stage

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))
    opportunities_edited_record = query.first()

    if opportunities_edited_record:
        for key, value in {
            "stage": stage,
            "value": value,
            "company_id": company_id,
            "contact_id": contact_id,
            "employee_id": employee_id,
            "opportunity_id": opportunity_id,
        }.items():
            setattr(opportunities_edited_record, key, value)

        db.commit()
        db.refresh(opportunities_edited_record)

        opportunities_edited_record = (
            opportunities_edited_record.to_dict()
            if hasattr(opportunities_edited_record, "to_dict")
            else vars(opportunities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_edited_record": opportunities_edited_record},
    }
    return res


async def delete_opportunities_opportunity_id(db: Session, opportunity_id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.opportunity_id == opportunity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunities_deleted = record_to_delete.to_dict()
    else:
        opportunities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_deleted": opportunities_deleted},
    }
    return res


async def put_products_product_id(db: Session, raw_data: schemas.PutProductsProductId):
    product_id: int = raw_data.product_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "name": name,
            "price": price,
            "product_id": product_id,
            "description": description,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def post_opportunity_products(
    db: Session, raw_data: schemas.PostOpportunityProducts
):
    opportunity_id: int = raw_data.opportunity_id
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    quoted_price: float = raw_data.quoted_price

    record_to_be_added = {
        "quantity": quantity,
        "product_id": product_id,
        "quoted_price": quoted_price,
        "opportunity_id": opportunity_id,
    }
    new_opportunity_products = models.OpportunityProducts(**record_to_be_added)
    db.add(new_opportunity_products)
    db.commit()
    db.refresh(new_opportunity_products)
    opportunity_products_inserted_record = new_opportunity_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "opportunity_products_inserted_record": opportunity_products_inserted_record
        },
    }
    return res


async def put_opportunity_products_opportunity_product_id(
    db: Session, raw_data: schemas.PutOpportunityProductsOpportunityProductId
):
    opportunity_product_id: int = raw_data.opportunity_product_id
    opportunity_id: int = raw_data.opportunity_id
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    quoted_price: float = raw_data.quoted_price

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )
    opportunity_products_edited_record = query.first()

    if opportunity_products_edited_record:
        for key, value in {
            "quantity": quantity,
            "product_id": product_id,
            "quoted_price": quoted_price,
            "opportunity_id": opportunity_id,
            "opportunity_product_id": opportunity_product_id,
        }.items():
            setattr(opportunity_products_edited_record, key, value)

        db.commit()
        db.refresh(opportunity_products_edited_record)

        opportunity_products_edited_record = (
            opportunity_products_edited_record.to_dict()
            if hasattr(opportunity_products_edited_record, "to_dict")
            else vars(opportunity_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "opportunity_products_edited_record": opportunity_products_edited_record
        },
    }
    return res


async def get_opportunity_products(db: Session):

    query = db.query(models.OpportunityProducts)

    opportunity_products_all = query.all()
    opportunity_products_all = (
        [new_data.to_dict() for new_data in opportunity_products_all]
        if opportunity_products_all
        else opportunity_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunity_products_all": opportunity_products_all},
    }
    return res


async def delete_opportunity_products_opportunity_product_id(
    db: Session, opportunity_product_id: int
):

    query = db.query(models.OpportunityProducts)
    query = query.filter(
        and_(
            models.OpportunityProducts.opportunity_product_id == opportunity_product_id
        )
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunity_products_deleted = record_to_delete.to_dict()
    else:
        opportunity_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunity_products_deleted": opportunity_products_deleted},
    }
    return res


async def get_companies(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_employees_employee_id(db: Session, request: Request):
    header_asa: str = request.headers.get("header-asa")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_companies(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_companies(db: Session, request: Request):
    header_asd: str = request.headers.get("header-asd")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    general_info: str = raw_data.general_info

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "company_id": company_id,
            "general_info": general_info,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    general_info: str = raw_data.general_info

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "company_id": company_id,
            "general_info": general_info,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    general_info: str = raw_data.general_info

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "company_id": company_id,
            "general_info": general_info,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def put_contacts_contact_id(db: Session, raw_data: schemas.PutContactsContactId):
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_titles: str = raw_data.job_titles
    email: str = raw_data.email
    sja: str = raw_data.sja

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "email": email,
            "job_title": job_title,
            "last_name": last_name,
            "company_id": company_id,
            "contact_id": contact_id,
            "first_name": first_name,
            "phone_number": phone_number,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": contacts_edited_record},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role

    record_to_be_added = {
        "role": role,
        "last_name": last_name,
        "first_name": first_name,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.address == first_name))

    asdasas = query.first()

    asdasas = (
        (asdasas.to_dict() if hasattr(asdasas, "to_dict") else vars(asdasas))
        if asdasas
        else asdasas
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def get_companies(db: Session):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role

    record_to_be_added = {
        "role": role,
        "last_name": last_name,
        "first_name": first_name,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    # hello add new code blokc
    asdasd: int = employees_inserted_record["employee_id"]

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res
