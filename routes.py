from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import clerk_authentication_clerk_authentication_package_group_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/rooms/')
async def post_rooms(raw_data: schemas.PostRooms, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_rooms(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hotels/id/')
async def get_hotels_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_hotels_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/hotels/')
async def post_hotels(raw_data: schemas.PostHotels, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_hotels(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/hotels/id/')
async def put_hotels_id(raw_data: schemas.PutHotelsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_hotels_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/rooms/')
async def get_rooms(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_rooms(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/rooms/id/')
async def put_rooms_id(raw_data: schemas.PutRoomsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_rooms_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/rooms/id/')
async def delete_rooms_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_rooms_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reviews/')
async def get_reviews(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_reviews(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/rooms/id/')
async def get_rooms_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_rooms_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/reviews/id/')
async def put_reviews_id(raw_data: schemas.PutReviewsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_reviews_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/hotels/id/')
async def delete_hotels_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_hotels_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hotels/')
async def get_hotels(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_hotels(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/reviews/')
async def post_reviews(raw_data: schemas.PostReviews, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_reviews(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/reviews/id/')
async def delete_reviews_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_reviews_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/bookings/')
async def get_bookings(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_bookings(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/bookings/')
async def post_bookings(raw_data: schemas.PostBookings, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_bookings(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/bookings/id/')
async def put_bookings_id(raw_data: schemas.PutBookingsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_bookings_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/bookings/id/')
async def delete_bookings_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_bookings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reviews/id/')
async def get_reviews_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_reviews_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/bookings/id/')
async def get_bookings_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_bookings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

