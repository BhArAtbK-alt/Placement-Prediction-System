from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from enum import Enum

class GenderEnum(str, Enum):
    male = "male"
    female = "female"
    other = "other"
    prefer_not_to_say = "prefer_not_to_say"

class StreamEnum(str, Enum):
    computer_science = "computer_science"
    information_technology = "information_technology"
    electronics_communication = "electronics_communication"
    mechanical = "mechanical"
    civil = "civil"
    electrical = "electrical"
    chemical = "chemical"
    other = "other"

class SkillLevelEnum(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"
    expert = "expert"
    
# Input Models
class TechnicalSkills(BaseModel):
    programming_languages: List[str] = []
    frameworks: List[str] = []
    databases: List[str] = []
    tools: List[str] = []
    overall_rating: int = Field(ge=1, le=10, description="Self-rated technical skill level 1-10")

class SoftSkills(BaseModel):
    communication: int = Field(ge=1, le=10)
    leadership: int = Field(ge=1, le=10)
    problem_solving: int = Field(ge=1, le=10)
    teamwork: int = Field(ge=1, le=10)
    time_management: int = Field(ge=1, le=10)

class AcademicPerformance(BaseModel):
    cgpa: float = Field(ge=0.0, le=10.0)
    tenth_percentage: float = Field(ge=0.0, le=100.0)
    twelfth_percentage: float = Field(ge=0.0, le=100.0)
    backlogs: int = Field(ge=0, description="Number of backlogs")
    current_semester: int = Field(ge=1, le=8)

class ExperienceDetails(BaseModel):
    internships_count: int = Field(ge=0)
    internship_duration_months: int = Field(ge=0)
    projects_count: int = Field(ge=0)
    hackathons_participated: int = Field(ge=0)
    certifications_count: int = Field(ge=0)

class InterviewReadiness(BaseModel):
    mock_interviews_attended: int = Field(ge=0)
    coding_test_score: Optional[int] = Field(None, ge=0, le=100)
    resume_quality: int = Field(ge=1, le=10)
    confidence_level: int = Field(ge=1, le=10)

class StudentProfile(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    age: int = Field(ge=17, le=30)
    gender: GenderEnum
    stream: StreamEnum
    
    # Academic Information
    academic_performance: AcademicPerformance
    
    # Skills
    technical_skills: TechnicalSkills
    soft_skills: SoftSkills
    
    # Experience
    experience: ExperienceDetails
    
    # Interview Readiness
    interview_readiness: InterviewReadiness
    
    # Additional Information
    extracurricular_activities: List[str] = []
    family_background: Optional[str] = None
    
    created_at: datetime = Field(default_factory=datetime.utcnow)

class StudentProfileCreate(BaseModel):
    name: str
    email: str
    age: int = Field(ge=17, le=30)
    gender: GenderEnum
    stream: StreamEnum
    academic_performance: AcademicPerformance
    technical_skills: TechnicalSkills
    soft_skills: SoftSkills
    experience: ExperienceDetails
    interview_readiness: InterviewReadiness
    extracurricular_activities: List[str] = []
    family_background: Optional[str] = None

# Output Models
class ModelPerformance(BaseModel):
    model_name: str
    accuracy: float
    precision: float
    recall: float
    f1_score: float

class FeatureImportance(BaseModel):
    feature_name: str
    importance_score: float
    description: str

class PlacementPrediction(BaseModel):
    student_id: str
    probability: float = Field(ge=0.0, le=1.0, description="Placement probability between 0 and 1")
    confidence_interval: List[float] = Field(description="95% confidence interval [lower, upper]")
    prediction_class: str = Field(description="Predicted class: 'Placed' or 'Not Placed'")
    
    # Model Performance
    best_model: str
    model_performances: List[ModelPerformance]
    
    # Feature Analysis
    feature_importance: List[FeatureImportance]
    
    # Timestamps
    predicted_at: datetime = Field(default_factory=datetime.utcnow)

class RecommendationCategory(str, Enum):
    academic = "academic"
    technical = "technical"
    soft_skills = "soft_skills"
    experience = "experience"
    interview_prep = "interview_prep"

class Recommendation(BaseModel):
    category: RecommendationCategory
    title: str
    description: str
    priority: int = Field(ge=1, le=5, description="Priority level 1-5 (5 being highest)")
    actionable_steps: List[str]
    estimated_timeline: str
    resources: List[str] = []

class AIRecommendations(BaseModel):
    student_id: str
    overall_assessment: str
    key_strengths: List[str]
    areas_for_improvement: List[str]
    recommendations: List[Recommendation]
    personalized_message: str
    generated_at: datetime = Field(default_factory=datetime.utcnow)

class PredictionResult(BaseModel):
    prediction: PlacementPrediction
    ai_recommendations: AIRecommendations

# Database Models
class PredictionHistory(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    student_id: str
    prediction_result: PredictionResult
    created_at: datetime = Field(default_factory=datetime.utcnow)