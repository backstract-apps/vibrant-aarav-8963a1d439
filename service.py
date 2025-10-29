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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def post_rooms(db: Session, raw_data: schemas.PostRooms):
    hotel_id: int = raw_data.hotel_id
    room_type: str = raw_data.room_type
    price_per_night: float = raw_data.price_per_night
    capacity: int = raw_data.capacity

    record_to_be_added = {
        "capacity": capacity,
        "hotel_id": hotel_id,
        "room_type": room_type,
        "price_per_night": price_per_night,
    }
    new_rooms = models.Rooms(**record_to_be_added)
    db.add(new_rooms)
    db.commit()
    db.refresh(new_rooms)
    rooms_inserted_record = new_rooms.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_inserted_record": rooms_inserted_record},
    }
    return res


async def get_hotels_id(db: Session, id: int):

    query = db.query(models.Hotels)
    query = query.filter(and_(models.Hotels.id == id))

    hotels_one = query.first()

    hotels_one = (
        (hotels_one.to_dict() if hasattr(hotels_one, "to_dict") else vars(hotels_one))
        if hotels_one
        else hotels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hotels_one": hotels_one},
    }
    return res


async def post_hotels(db: Session, raw_data: schemas.PostHotels):
    name: str = raw_data.name
    address: str = raw_data.address
    city: str = raw_data.city
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "city": city,
        "name": name,
        "address": address,
        "created_at": created_at,
        "description": description,
    }
    new_hotels = models.Hotels(**record_to_be_added)
    db.add(new_hotels)
    db.commit()
    db.refresh(new_hotels)
    hotels_inserted_record = new_hotels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hotels_inserted_record": hotels_inserted_record},
    }
    return res


async def put_hotels_id(db: Session, raw_data: schemas.PutHotelsId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    city: str = raw_data.city
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    query = db.query(models.Hotels)
    query = query.filter(and_(models.Hotels.id == id))
    hotels_edited_record = query.first()

    if hotels_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "address": address,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(hotels_edited_record, key, value)

        db.commit()
        db.refresh(hotels_edited_record)

        hotels_edited_record = (
            hotels_edited_record.to_dict()
            if hasattr(hotels_edited_record, "to_dict")
            else vars(hotels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hotels_edited_record": hotels_edited_record},
    }
    return res


async def get_rooms(db: Session):

    query = db.query(models.Rooms)

    rooms_all = query.all()
    rooms_all = (
        [new_data.to_dict() for new_data in rooms_all] if rooms_all else rooms_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_all": rooms_all},
    }
    return res


async def put_rooms_id(db: Session, raw_data: schemas.PutRoomsId):
    id: int = raw_data.id
    hotel_id: int = raw_data.hotel_id
    room_type: str = raw_data.room_type
    price_per_night: float = raw_data.price_per_night
    capacity: int = raw_data.capacity

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.id == id))
    rooms_edited_record = query.first()

    if rooms_edited_record:
        for key, value in {
            "id": id,
            "capacity": capacity,
            "hotel_id": hotel_id,
            "room_type": room_type,
            "price_per_night": price_per_night,
        }.items():
            setattr(rooms_edited_record, key, value)

        db.commit()
        db.refresh(rooms_edited_record)

        rooms_edited_record = (
            rooms_edited_record.to_dict()
            if hasattr(rooms_edited_record, "to_dict")
            else vars(rooms_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_edited_record": rooms_edited_record},
    }
    return res


async def delete_rooms_id(db: Session, id: int):

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rooms_deleted = record_to_delete.to_dict()
    else:
        rooms_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_deleted": rooms_deleted},
    }
    return res


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_rooms_id(db: Session, id: int):

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.id == id))

    rooms_one = query.first()

    rooms_one = (
        (rooms_one.to_dict() if hasattr(rooms_one, "to_dict") else vars(rooms_one))
        if rooms_one
        else rooms_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_one": rooms_one},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    hotel_id: int = raw_data.hotel_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = raw_data.created_at

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "user_id": user_id,
            "hotel_id": hotel_id,
            "created_at": created_at,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()
        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_hotels_id(db: Session, id: int):

    query = db.query(models.Hotels)
    query = query.filter(and_(models.Hotels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hotels_deleted = record_to_delete.to_dict()
    else:
        hotels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hotels_deleted": hotels_deleted},
    }
    return res


async def get_hotels(db: Session):

    query = db.query(models.Hotels)

    hotels_all = query.all()
    hotels_all = (
        [new_data.to_dict() for new_data in hotels_all] if hotels_all else hotels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hotels_all": hotels_all},
    }
    return res


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    user_id: int = raw_data.user_id
    hotel_id: int = raw_data.hotel_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "user_id": user_id,
        "hotel_id": hotel_id,
        "created_at": created_at,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    room_id: int = raw_data.room_id
    check_in_date: datetime.date = raw_data.check_in_date
    check_out_date: datetime.date = raw_data.check_out_date
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "status": status,
        "room_id": room_id,
        "user_id": user_id,
        "created_at": created_at,
        "total_price": total_price,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    room_id: int = raw_data.room_id
    check_in_date: datetime.date = raw_data.check_in_date
    check_out_date: datetime.date = raw_data.check_out_date
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    created_at: str = raw_data.created_at

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "room_id": room_id,
            "user_id": user_id,
            "created_at": created_at,
            "total_price": total_price,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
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


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    created_at: str = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def delete_users_id(db: Session, id: int):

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


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res
