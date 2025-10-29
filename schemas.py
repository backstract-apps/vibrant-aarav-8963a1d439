from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Hotels(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadHotels(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Rooms(BaseModel):
    hotel_id: Optional[int]=None
    room_type: Optional[str]=None
    price_per_night: Optional[float]=None
    capacity: Optional[int]=None


class ReadRooms(BaseModel):
    hotel_id: Optional[int]=None
    room_type: Optional[str]=None
    price_per_night: Optional[float]=None
    capacity: Optional[int]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    room_id: Optional[int]=None
    check_in_date: Optional[datetime.date]=None
    check_out_date: Optional[datetime.date]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    room_id: Optional[int]=None
    check_in_date: Optional[datetime.date]=None
    check_out_date: Optional[datetime.date]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[int]=None
    hotel_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[int]=None
    hotel_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRooms(BaseModel):
    hotel_id: Optional[int]=None
    room_type: Optional[str]=None
    price_per_night: Optional[Any]=None
    capacity: Optional[int]=None

    class Config:
        from_attributes = True



class PostHotels(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutHotelsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRoomsId(BaseModel):
    id: Optional[int]=None
    hotel_id: Optional[int]=None
    room_type: Optional[str]=None
    price_per_night: Optional[Any]=None
    capacity: Optional[int]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    hotel_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[int]=None
    hotel_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    room_id: Optional[int]=None
    check_in_date: Optional[Any]=None
    check_out_date: Optional[Any]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    room_id: Optional[int]=None
    check_in_date: Optional[Any]=None
    check_out_date: Optional[Any]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

