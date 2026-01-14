from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    height_cm: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    height_cm: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    daily_calories_target: Optional[Union[int, float]]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal_type: Optional[str]=None
    daily_calories_target: Optional[Union[int, float]]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    name: Optional[str]=None
    serving_size: Optional[float]=None
    nutritional_data_json: Optional[str]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    name: Optional[str]=None
    serving_size: Optional[float]=None
    nutritional_data_json: Optional[str]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostGoals(BaseModel):
    user_id: Optional[Any]=None
    goal_type: Optional[str]=None
    daily_calories_target: Optional[Any]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    user_id: Optional[Any]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    recipe_id: Optional[Any]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    name: Optional[str]=None
    serving_size: Optional[Any]=None
    nutritional_data_json: Optional[str]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    serving_size: Optional[Any]=None
    nutritional_data_json: Optional[str]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    height_cm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    height_cm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    goal_type: Optional[str]=None
    daily_calories_target: Optional[Any]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Any]=None
    recipe_id: Optional[Any]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    calories_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
