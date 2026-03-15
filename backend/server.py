from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
import logging
from pathlib import Path
from typing import List, Dict, Any
import uuid
from datetime import datetime

# Import our models and services
from models import (
    StudentProfile, StudentProfileCreate, PlacementPrediction, 
    AIRecommendations, PredictionResult, PredictionHistory,
    ModelPerformance
)
from ml_service import ml_service
from ai_recommendation_service import ai_recommendation_service

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(
    title="College Placement Prediction System",
    description="AI-powered placement prediction and career guidance for college students",
    version="1.0.0"
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Health check endpoint
@api_router.get("/")
async def root():
    return {
        "message": "College Placement Prediction System API",
        "version": "1.0.0",
        "status": "active",
        "ml_models_trained": ml_service.is_trained
    }

@api_router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "ml_service": "operational" if ml_service.is_trained else "training",
        "ai_service": "operational",
        "database": "connected"
    }

# Student profile endpoints
@api_router.post("/students", response_model=StudentProfile)
async def create_student_profile(student_data: StudentProfileCreate):
    """Create a new student profile"""
    try:
        # Create student profile
        student = StudentProfile(**student_data.dict())
        
        # Store in database
        await db.student_profiles.insert_one(student.dict())
        
        logger.info(f"Created student profile: {student.id}")
        return student
        
    except Exception as e:
        logger.error(f"Error creating student profile: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/students/{student_id}", response_model=StudentProfile)
async def get_student_profile(student_id: str):
    """Get student profile by ID"""
    try:
        student_data = await db.student_profiles.find_one({"id": student_id})
        if not student_data:
            raise HTTPException(status_code=404, detail="Student profile not found")
        
        return StudentProfile(**student_data)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving student profile: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/students", response_model=List[StudentProfile])
async def list_student_profiles(skip: int = 0, limit: int = 100):
    """List all student profiles with pagination"""
    try:
        students_data = await db.student_profiles.find().skip(skip).limit(limit).to_list(1000)
        return [StudentProfile(**student) for student in students_data]
        
    except Exception as e:
        logger.error(f"Error listing student profiles: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ML Model endpoints
@api_router.get("/models/performance", response_model=List[ModelPerformance])
async def get_model_performance():
    """Get performance metrics of all trained models"""
    try:
        if not ml_service.is_trained:
            raise HTTPException(status_code=503, detail="Models not trained yet")
        
        return list(ml_service.model_performances.values())
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting model performance: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/models/retrain")
async def retrain_models():
    """Retrain all ML models"""
    try:
        logger.info("Starting model retraining...")
        ml_service.train_models()
        
        return {
            "message": "Models retrained successfully",
            "best_model": ml_service.best_model_name,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error(f"Error retraining models: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Prediction endpoints
@api_router.post("/predict", response_model=PredictionResult)
async def predict_placement(student_data: StudentProfileCreate):
    """Predict placement probability and generate AI recommendations"""
    try:
        if not ml_service.is_trained:
            raise HTTPException(status_code=503, detail="ML models not trained yet")
        
        # Create student profile
        student = StudentProfile(**student_data.dict())
        
        # Store student profile
        await db.student_profiles.insert_one(student.dict())
        
        # Generate ML prediction
        logger.info(f"Generating placement prediction for student: {student.id}")
        prediction = ml_service.predict_placement(student)
        
        # Generate AI recommendations
        logger.info(f"Generating AI recommendations for student: {student.id}")
        ai_recommendations = await ai_recommendation_service.generate_recommendations(student, prediction)
        
        # Create complete prediction result
        result = PredictionResult(
            prediction=prediction,
            ai_recommendations=ai_recommendations
        )
        
        # Store prediction history
        history = PredictionHistory(
            student_id=student.id,
            prediction_result=result
        )
        await db.prediction_history.insert_one(history.dict())
        
        logger.info(f"Placement prediction completed for student: {student.id}")
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error predicting placement: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/predict/{student_id}", response_model=PredictionResult)
async def predict_placement_for_existing_student(student_id: str):
    """Predict placement for an existing student profile"""
    try:
        if not ml_service.is_trained:
            raise HTTPException(status_code=503, detail="ML models not trained yet")
        
        # Get student profile
        student_data = await db.student_profiles.find_one({"id": student_id})
        if not student_data:
            raise HTTPException(status_code=404, detail="Student profile not found")
        
        student = StudentProfile(**student_data)
        
        # Generate prediction and recommendations
        prediction = ml_service.predict_placement(student)
        ai_recommendations = await ai_recommendation_service.generate_recommendations(student, prediction)
        
        result = PredictionResult(
            prediction=prediction,
            ai_recommendations=ai_recommendations
        )
        
        # Store prediction history
        history = PredictionHistory(
            student_id=student.id,
            prediction_result=result
        )
        await db.prediction_history.insert_one(history.dict())
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error predicting placement for existing student: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# History and analytics endpoints
@api_router.get("/predictions/history/{student_id}", response_model=List[PredictionHistory])
async def get_student_prediction_history(student_id: str):
    """Get prediction history for a specific student"""
    try:
        history_data = await db.prediction_history.find(
            {"student_id": student_id}
        ).sort("created_at", -1).to_list(100)
        
        return [PredictionHistory(**history) for history in history_data]
        
    except Exception as e:
        logger.error(f"Error getting prediction history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/analytics/overview")
async def get_analytics_overview():
    """Get overall analytics and statistics"""
    try:
        # Get student count
        total_students = await db.student_profiles.count_documents({})
        
        # Get prediction count
        total_predictions = await db.prediction_history.count_documents({})
        
        # Get recent predictions with placement probabilities
        recent_predictions = await db.prediction_history.find().sort("created_at", -1).limit(100).to_list(100)
        
        placement_probabilities = [
            pred["prediction_result"]["prediction"]["probability"] 
            for pred in recent_predictions
        ]
        
        avg_placement_probability = sum(placement_probabilities) / len(placement_probabilities) if placement_probabilities else 0
        
        # Stream distribution
        stream_pipeline = [
            {"$group": {"_id": "$stream", "count": {"$sum": 1}}}
        ]
        stream_distribution = await db.student_profiles.aggregate(stream_pipeline).to_list(100)
        
        return {
            "total_students": total_students,
            "total_predictions": total_predictions,
            "average_placement_probability": avg_placement_probability,
            "stream_distribution": stream_distribution,
            "ml_models_trained": ml_service.is_trained,
            "best_model": ml_service.best_model_name if ml_service.is_trained else None
        }
        
    except Exception as e:
        logger.error(f"Error getting analytics overview: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Sample data endpoint for testing
@api_router.get("/sample-data/student")
async def get_sample_student_data():
    """Get sample student data for testing the UI"""
    return {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 21,
        "gender": "male",
        "stream": "computer_science",
        "academic_performance": {
            "cgpa": 8.2,
            "tenth_percentage": 85.5,
            "twelfth_percentage": 82.3,
            "backlogs": 0,
            "current_semester": 6
        },
        "technical_skills": {
            "programming_languages": ["Python", "Java", "JavaScript"],
            "frameworks": ["React", "Django", "Spring Boot"],
            "databases": ["MySQL", "MongoDB"],
            "tools": ["Git", "Docker", "AWS"],
            "overall_rating": 7
        },
        "soft_skills": {
            "communication": 8,
            "leadership": 7,
            "problem_solving": 8,
            "teamwork": 9,
            "time_management": 7
        },
        "experience": {
            "internships_count": 2,
            "internship_duration_months": 6,
            "projects_count": 4,
            "hackathons_participated": 3,
            "certifications_count": 2
        },
        "interview_readiness": {
            "mock_interviews_attended": 5,
            "coding_test_score": 78,
            "resume_quality": 8,
            "confidence_level": 7
        },
        "extracurricular_activities": ["Coding Club", "Tech Fest Organizing", "Volunteering"]
    }

# Include the router in the main app
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("Starting College Placement Prediction System...")
    logger.info(f"ML Service trained: {ml_service.is_trained}")
    logger.info("AI Recommendation Service initialized")
    
@app.on_event("shutdown")
async def shutdown_db_client():
    """Clean up resources on shutdown"""
    client.close()
    logger.info("Database connection closed")
