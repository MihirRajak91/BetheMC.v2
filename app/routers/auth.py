from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import timedelta, datetime
import logging
from bson import ObjectId

from app.models.user import UserCreate, UserResponse, Token, UserUpdate
from app.core.security import verify_password, get_password_hash, create_access_token, verify_token
from app.core.database import get_database, Collections
from app.core.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()
security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db = Depends(get_database)
):
    """Get current authenticated user"""
    try:
        payload = verify_token(credentials.credentials)
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials"
            )
        
        user = await db[Collections.USERS].find_one({"_id": ObjectId(user_id)})
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )
        
        return user
    except Exception as e:
        logger.error(f"Authentication error: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db = Depends(get_database)):
    """Register a new user"""
    try:
        # Check if user already exists
        existing_user = await db[Collections.USERS].find_one({
            "$or": [
                {"email": user_data.email},
                {"username": user_data.username}
            ]
        })
        
        if existing_user:
            if existing_user["email"] == user_data.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already taken"
                )
        
        # Create new user
        user_dict = user_data.dict()
        user_dict["password_hash"] = get_password_hash(user_data.password)
        del user_dict["password"]
        user_dict["game_stats"] = {
            "total_playtime": 0,
            "stories_completed": 0,
            "choices_made": 0,
            "pokemon_caught": 0,
            "badges_earned": 0
        }
        user_dict["created_at"] = datetime.utcnow()
        user_dict["updated_at"] = datetime.utcnow()
        
        # Insert user
        result = await db[Collections.USERS].insert_one(user_dict)
        user_dict["_id"] = result.inserted_id
        
        # Convert to response model
        user_response = UserResponse(
            id=str(result.inserted_id),
            **{k: v for k, v in user_dict.items() if k not in ["_id", "password_hash"]}
        )
        
        logger.info(f"New user registered: {user_data.username}")
        return user_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@router.post("/login", response_model=Token)
async def login(email: str, password: str, db = Depends(get_database)):
    """Login user and return access token"""
    try:
        # Find user by email
        user = await db[Collections.USERS].find_one({"email": email})
        
        if not user or not verify_password(password, user["password_hash"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        
        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": str(user["_id"])},
            expires_delta=access_token_expires
        )
        
        logger.info(f"User logged in: {user['username']}")
        return {"access_token": access_token, "token_type": "bearer"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user = Depends(get_current_user)):
    """Get current user information"""
    try:
        user_response = UserResponse(
            id=str(current_user["_id"]),
            **{k: v for k, v in current_user.items() if k not in ["_id", "password_hash"]}
        )
        return user_response
    except Exception as e:
        logger.error(f"Error getting user info: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get user information"
        )

@router.put("/me", response_model=UserResponse)
async def update_current_user(
    user_update: UserUpdate,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Update current user information"""
    try:
        update_data = user_update.dict(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No data to update"
            )
        
        # Check if username/email already taken by another user
        if "username" in update_data or "email" in update_data:
            query_conditions = []
            if "username" in update_data:
                query_conditions.append({"username": update_data["username"]})
            if "email" in update_data:
                query_conditions.append({"email": update_data["email"]})
            
            existing_user = await db[Collections.USERS].find_one({
                "$and": [
                    {"_id": {"$ne": current_user["_id"]}},
                    {"$or": query_conditions}
                ]
            })
            
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username or email already taken"
                )
        
        update_data["updated_at"] = datetime.utcnow()
        
        # Update user
        await db[Collections.USERS].update_one(
            {"_id": current_user["_id"]},
            {"$set": update_data}
        )
        
        # Get updated user
        updated_user = await db[Collections.USERS].find_one({"_id": current_user["_id"]})
        
        user_response = UserResponse(
            id=str(updated_user["_id"]),
            **{k: v for k, v in updated_user.items() if k not in ["_id", "password_hash"]}
        )
        
        logger.info(f"User updated: {updated_user['username']}")
        return user_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Update user error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update user"
        )

@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_current_user(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Delete current user account"""
    try:
        # Delete all user related data
        user_id = current_user["_id"]
        
        # Delete user's game sessions
        await db[Collections.GAME_SESSIONS].delete_many({"user_id": str(user_id)})
        
        # Delete user's Pokemon teams
        await db[Collections.PLAYER_TEAMS].delete_many({"user_id": str(user_id)})
        
        # Delete user's inventories
        await db[Collections.INVENTORIES].delete_many({"user_id": str(user_id)})
        
        # Delete user's story histories
        await db[Collections.STORY_HISTORIES].delete_many({"user_id": str(user_id)})
        
        # Delete user account
        await db[Collections.USERS].delete_one({"_id": user_id})
        
        logger.info(f"User deleted: {current_user['username']}")
        
    except Exception as e:
        logger.error(f"Delete user error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete user account"
        )
