from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_meal_logs(db: Session):

    query = db.query(models.MealLogs)

    meal_logs_all = query.all()
    meal_logs_all = (
        [new_data.to_dict() for new_data in meal_logs_all]
        if meal_logs_all
        else meal_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_all": meal_logs_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_goals(db: Session, raw_data: schemas.PostGoals):
    user_id: Union[int, float] = raw_data.user_id
    goal_type: str = raw_data.goal_type
    daily_calories_target: Union[int, float] = raw_data.daily_calories_target
    macro_split_json: str = raw_data.macro_split_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "goal_type": goal_type,
        "created_at_dt": created_at_dt,
        "macro_split_json": macro_split_json,
        "daily_calories_target": daily_calories_target,
    }
    new_goals = models.Goals(**record_to_be_added)
    db.add(new_goals)
    db.commit()
    # db.refresh(new_goals)
    goals_inserted_record = new_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_inserted_record": goals_inserted_record},
    }
    return res


async def get_subscriptions_id(db: Session, id: Union[int, float]):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    subscriptions_one = query.first()

    subscriptions_one = (
        (
            subscriptions_one.to_dict()
            if hasattr(subscriptions_one, "to_dict")
            else vars(subscriptions_one)
        )
        if subscriptions_one
        else subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_one": subscriptions_one},
    }
    return res


async def post_subscriptions(db: Session, raw_data: schemas.PostSubscriptions):
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "plan_name": plan_name,
        "end_date_dt": end_date_dt,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_subscriptions = models.Subscriptions(**record_to_be_added)
    db.add(new_subscriptions)
    db.commit()
    # db.refresh(new_subscriptions)
    subscriptions_inserted_record = new_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_inserted_record": subscriptions_inserted_record},
    }
    return res


async def put_subscriptions_id(db: Session, raw_data: schemas.PutSubscriptionsId):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))
    subscriptions_edited_record = query.first()

    if subscriptions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "plan_name": plan_name,
            "end_date_dt": end_date_dt,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(subscriptions_edited_record, key, value)

        db.commit()

        # db.refresh(subscriptions_edited_record)

        subscriptions_edited_record = (
            subscriptions_edited_record.to_dict()
            if hasattr(subscriptions_edited_record, "to_dict")
            else vars(subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_edited_record": subscriptions_edited_record},
    }
    return res


async def delete_subscriptions_id(db: Session, id: Union[int, float]):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscriptions_deleted = record_to_delete.to_dict()
    else:
        subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_deleted": subscriptions_deleted},
    }
    return res


async def get_meal_logs_id(db: Session, id: Union[int, float]):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    meal_logs_one = query.first()

    meal_logs_one = (
        (
            meal_logs_one.to_dict()
            if hasattr(meal_logs_one, "to_dict")
            else vars(meal_logs_one)
        )
        if meal_logs_one
        else meal_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_one": meal_logs_one},
    }
    return res


async def put_meal_logs_id(db: Session, raw_data: schemas.PutMealLogsId):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    calories_consumed: Union[int, float] = raw_data.calories_consumed

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))
    meal_logs_edited_record = query.first()

    if meal_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "calories_consumed": calories_consumed,
        }.items():
            setattr(meal_logs_edited_record, key, value)

        db.commit()

        # db.refresh(meal_logs_edited_record)

        meal_logs_edited_record = (
            meal_logs_edited_record.to_dict()
            if hasattr(meal_logs_edited_record, "to_dict")
            else vars(meal_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_edited_record": meal_logs_edited_record},
    }
    return res


async def delete_meal_logs_id(db: Session, id: Union[int, float]):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_logs_deleted = record_to_delete.to_dict()
    else:
        meal_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_deleted": meal_logs_deleted},
    }
    return res


async def get_recipes_id(db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    name: str = raw_data.name
    serving_size: float = raw_data.serving_size
    nutritional_data_json: str = raw_data.nutritional_data_json
    ingredients_json: str = raw_data.ingredients_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "serving_size": serving_size,
        "created_at_dt": created_at_dt,
        "ingredients_json": ingredients_json,
        "nutritional_data_json": nutritional_data_json,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    serving_size: float = raw_data.serving_size
    nutritional_data_json: str = raw_data.nutritional_data_json
    ingredients_json: str = raw_data.ingredients_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "serving_size": serving_size,
            "created_at_dt": created_at_dt,
            "ingredients_json": ingredients_json,
            "nutritional_data_json": nutritional_data_json,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_recipes_id(db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_users_id(db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password: str = raw_data.password
    first_name: str = raw_data.first_name
    height_cm: Union[int, float] = raw_data.height_cm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "height_cm": height_cm,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    first_name: str = raw_data.first_name
    height_cm: Union[int, float] = raw_data.height_cm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "height_cm": height_cm,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def put_goals_id(db: Session, raw_data: schemas.PutGoalsId):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    goal_type: str = raw_data.goal_type
    daily_calories_target: Union[int, float] = raw_data.daily_calories_target
    macro_split_json: str = raw_data.macro_split_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))
    goals_edited_record = query.first()

    if goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "goal_type": goal_type,
            "created_at_dt": created_at_dt,
            "macro_split_json": macro_split_json,
            "daily_calories_target": daily_calories_target,
        }.items():
            setattr(goals_edited_record, key, value)

        db.commit()

        # db.refresh(goals_edited_record)

        goals_edited_record = (
            goals_edited_record.to_dict()
            if hasattr(goals_edited_record, "to_dict")
            else vars(goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_edited_record": goals_edited_record},
    }
    return res


async def delete_goals_id(db: Session, id: Union[int, float]):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        goals_deleted = record_to_delete.to_dict()
    else:
        goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_deleted": goals_deleted},
    }
    return res


async def get_subscriptions(db: Session):

    query = db.query(models.Subscriptions)

    subscriptions_all = query.all()
    subscriptions_all = (
        [new_data.to_dict() for new_data in subscriptions_all]
        if subscriptions_all
        else subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_all": subscriptions_all},
    }
    return res


async def get_goals(db: Session):

    query = db.query(models.Goals)

    goals_all = query.all()
    goals_all = (
        [new_data.to_dict() for new_data in goals_all] if goals_all else goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_all": goals_all},
    }
    return res


async def post_meal_logs(db: Session, raw_data: schemas.PostMealLogs):
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    calories_consumed: Union[int, float] = raw_data.calories_consumed

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "calories_consumed": calories_consumed,
    }
    new_meal_logs = models.MealLogs(**record_to_be_added)
    db.add(new_meal_logs)
    db.commit()
    # db.refresh(new_meal_logs)
    meal_logs_inserted_record = new_meal_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_inserted_record": meal_logs_inserted_record},
    }
    return res


async def get_goals_id(db: Session, id: Union[int, float]):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    goals_one = query.first()

    goals_one = (
        (goals_one.to_dict() if hasattr(goals_one, "to_dict") else vars(goals_one))
        if goals_one
        else goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_one": goals_one},
    }
    return res
