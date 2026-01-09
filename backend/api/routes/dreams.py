"""
Dreams API Routes
CRUD operations for dream records and analysis
"""
from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.dependencies import get_current_user, get_db
from backend.models.schemas import (
    DreamAnalysis,
    DreamCreate,
    DreamResponse,
    DreamUpdate,
    User,
)
from backend.services.ai_service import AIService
from backend.services.dream_service import DreamService

router = APIRouter()


@router.post("/", response_model=DreamResponse, status_code=status.HTTP_201_CREATED)
async def create_dream(
    dream_data: DreamCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DreamResponse:
    """
    Create a new dream record
    
    - **text**: Dream description/report
    - **date**: When the dream occurred (optional, defaults to now)
    - **tags**: Optional tags for categorization
    """
    dream_service = DreamService(db)
    dream = await dream_service.create_dream(
        user_id=current_user.id,
        dream_data=dream_data,
    )
    return dream


@router.get("/", response_model=List[DreamResponse])
async def list_dreams(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    tags: Optional[List[str]] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> List[DreamResponse]:
    """
    List user's dreams with pagination
    
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    - **tags**: Filter by tags (optional)
    """
    dream_service = DreamService(db)
    dreams = await dream_service.get_user_dreams(
        user_id=current_user.id,
        skip=skip,
        limit=limit,
        tags=tags,
    )
    return dreams


@router.get("/{dream_id}", response_model=DreamResponse)
async def get_dream(
    dream_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DreamResponse:
    """Get a specific dream by ID"""
    dream_service = DreamService(db)
    dream = await dream_service.get_dream(dream_id=dream_id, user_id=current_user.id)
    
    if not dream:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dream not found",
        )
    
    return dream


@router.put("/{dream_id}", response_model=DreamResponse)
async def update_dream(
    dream_id: UUID,
    dream_data: DreamUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DreamResponse:
    """Update a dream record"""
    dream_service = DreamService(db)
    dream = await dream_service.update_dream(
        dream_id=dream_id,
        user_id=current_user.id,
        dream_data=dream_data,
    )
    
    if not dream:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dream not found",
        )
    
    return dream


@router.delete("/{dream_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_dream(
    dream_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> None:
    """Delete a dream record"""
    dream_service = DreamService(db)
    deleted = await dream_service.delete_dream(
        dream_id=dream_id,
        user_id=current_user.id,
    )
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dream not found",
        )


@router.post("/{dream_id}/analyze", response_model=DreamAnalysis)
async def analyze_dream(
    dream_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DreamAnalysis:
    """
    Analyze a dream using AI
    
    Uses Claude API to analyze dream content and extract:
    - Emotional themes
    - Recurring symbols
    - Potential meanings
    - Categories (people, places, objects, emotions, actions)
    """
    dream_service = DreamService(db)
    ai_service = AIService()
    
    # Get dream
    dream = await dream_service.get_dream(dream_id=dream_id, user_id=current_user.id)
    if not dream:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dream not found",
        )
    
    # Analyze with AI
    analysis = await ai_service.analyze_dream(dream.text)
    
    # Save analysis
    await dream_service.save_analysis(dream_id=dream_id, analysis=analysis)
    
    return analysis


@router.get("/{dream_id}/similar", response_model=List[DreamResponse])
async def find_similar_dreams(
    dream_id: UUID,
    limit: int = Query(5, ge=1, le=20),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> List[DreamResponse]:
    """
    Find similar dreams based on content and themes
    
    Uses semantic similarity to find related dreams
    """
    dream_service = DreamService(db)
    ai_service = AIService()
    
    # Get dream
    dream = await dream_service.get_dream(dream_id=dream_id, user_id=current_user.id)
    if not dream:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dream not found",
        )
    
    # Find similar
    similar_dreams = await dream_service.find_similar_dreams(
        dream_text=dream.text,
        user_id=current_user.id,
        limit=limit,
        exclude_id=dream_id,
    )
    
    return similar_dreams


@router.get("/stats/overview")
async def get_dream_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    """
    Get user's dream statistics

    Returns:
    - Total dreams
    - Dreams per month
    - Most common tags
    - Common themes
    """
    dream_service = DreamService(db)
    stats = await dream_service.get_user_stats(user_id=current_user.id)
    return stats
