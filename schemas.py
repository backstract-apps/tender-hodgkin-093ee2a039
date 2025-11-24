from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    user_type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    user_type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    hourly_rate: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    driver_id: Optional[int]=None
    spot_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBookings(BaseModel):
    driver_id: Optional[int]=None
    spot_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    assigned_user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    contact_type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadContacts(BaseModel):
    assigned_user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    contact_type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    created_at: Optional[Any]=None


class ReadInteractions(BaseModel):
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    driver_id: Optional[int]=None
    spot_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    assigned_user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    contact_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    contact_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    hourly_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    user_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Optional[int]=None
    driver_id: Optional[int]=None
    spot_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    interaction_type: Optional[str]=None
    summary: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    user_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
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


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
