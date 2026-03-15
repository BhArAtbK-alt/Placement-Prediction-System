from dotenv import load_dotenv
load_dotenv()

import os
from typing import List
from emergentintegrations.llm.chat import LlmChat, UserMessage
from models import (
    StudentProfile, PlacementPrediction, AIRecommendations, 
    Recommendation, RecommendationCategory
)
import logging
import json
import asyncio

logger = logging.getLogger(__name__)

class AIRecommendationService:
    def __init__(self):
        self.api_key = os.environ.get('EMERGENT_LLM_KEY')
        if not self.api_key:
            raise ValueError("EMERGENT_LLM_KEY not found in environment variables")
        
        # Initialize LLM chat with career guidance system message
        self.chat = LlmChat(
            api_key=self.api_key,
            session_id="placement_advisor",
            system_message="""You are an expert career counselor and placement advisor specializing in helping college students improve their job placement prospects. 

Your role is to:
1. Analyze student profiles and placement predictions
2. Provide actionable, personalized career guidance
3. Suggest specific improvement strategies across different areas
4. Offer realistic timelines and resources
5. Maintain an encouraging but honest tone

When providing recommendations:
- Focus on the most impactful improvements first
- Provide specific, actionable steps
- Include relevant resources and learning materials
- Consider the student's current level and background
- Be encouraging while being realistic about timelines

Areas to cover:
- Academic improvement strategies
- Technical skill development
- Soft skills enhancement  
- Experience building (internships, projects)
- Interview preparation
- Resume and professional profile improvement"""
        ).with_model("openai", "gpt-4o-mini")
    
    async def generate_recommendations(
        self, 
        profile: StudentProfile, 
        prediction: PlacementPrediction
    ) -> AIRecommendations:
        """Generate AI-powered personalized recommendations"""
        
        try:
            # Prepare student data for analysis
            student_analysis = self._prepare_student_analysis(profile, prediction)
            
            # Generate recommendations using LLM
            recommendations_data = await self._get_llm_recommendations(student_analysis)
            
            # Parse and structure recommendations
            ai_recommendations = self._structure_recommendations(
                profile.id, 
                recommendations_data, 
                profile, 
                prediction
            )
            
            return ai_recommendations
            
        except Exception as e:
            logger.error(f"Error generating AI recommendations: {str(e)}")
            # Return fallback recommendations
            return self._get_fallback_recommendations(profile.id, prediction)
    
    def _prepare_student_analysis(self, profile: StudentProfile, prediction: PlacementPrediction) -> str:
        """Prepare comprehensive student analysis for LLM"""
        
        analysis = f"""
STUDENT PROFILE ANALYSIS:

BASIC INFORMATION:
- Name: {profile.name}
- Age: {profile.age}
- Engineering Stream: {profile.stream.value}
- Gender: {profile.gender.value}

ACADEMIC PERFORMANCE:
- CGPA: {profile.academic_performance.cgpa}/10.0
- 10th Grade: {profile.academic_performance.tenth_percentage}%
- 12th Grade: {profile.academic_performance.twelfth_percentage}%
- Backlogs: {profile.academic_performance.backlogs}
- Current Semester: {profile.academic_performance.current_semester}

TECHNICAL SKILLS:
- Overall Rating: {profile.technical_skills.overall_rating}/10
- Programming Languages: {', '.join(profile.technical_skills.programming_languages) if profile.technical_skills.programming_languages else 'None specified'}
- Frameworks: {', '.join(profile.technical_skills.frameworks) if profile.technical_skills.frameworks else 'None specified'}
- Databases: {', '.join(profile.technical_skills.databases) if profile.technical_skills.databases else 'None specified'}
- Tools: {', '.join(profile.technical_skills.tools) if profile.technical_skills.tools else 'None specified'}

SOFT SKILLS:
- Communication: {profile.soft_skills.communication}/10
- Leadership: {profile.soft_skills.leadership}/10
- Problem Solving: {profile.soft_skills.problem_solving}/10
- Teamwork: {profile.soft_skills.teamwork}/10
- Time Management: {profile.soft_skills.time_management}/10

EXPERIENCE:
- Internships: {profile.experience.internships_count} ({profile.experience.internship_duration_months} months total)
- Projects: {profile.experience.projects_count}
- Hackathons: {profile.experience.hackathons_participated}
- Certifications: {profile.experience.certifications_count}

INTERVIEW READINESS:
- Mock Interviews Attended: {profile.interview_readiness.mock_interviews_attended}
- Coding Test Score: {profile.interview_readiness.coding_test_score if profile.interview_readiness.coding_test_score else 'Not available'}
- Resume Quality: {profile.interview_readiness.resume_quality}/10
- Confidence Level: {profile.interview_readiness.confidence_level}/10

PLACEMENT PREDICTION RESULTS:
- Placement Probability: {prediction.probability:.2%}
- Prediction Class: {prediction.prediction_class}
- Best ML Model Used: {prediction.best_model}
- Confidence Interval: {prediction.confidence_interval[0]:.2%} - {prediction.confidence_interval[1]:.2%}

TOP FEATURE IMPORTANCE (factors affecting placement):
"""
        
        # Add top 5 feature importance
        for i, feature in enumerate(prediction.feature_importance[:5]):
            analysis += f"- {feature.description}: {feature.importance_score:.3f} importance\n"
        
        analysis += f"\nEXTRACURRICULAR ACTIVITIES: {', '.join(profile.extracurricular_activities) if profile.extracurricular_activities else 'None specified'}"
        
        return analysis
    
    async def _get_llm_recommendations(self, student_analysis: str) -> str:
        """Get recommendations from LLM"""
        
        prompt = f"""
Based on the following student profile and placement prediction analysis, provide comprehensive, personalized career guidance and recommendations:

{student_analysis}

Please provide your response in the following JSON format (ensure valid JSON):

{{
    "overall_assessment": "Brief overall assessment of the student's placement prospects and current standing",
    "key_strengths": ["strength1", "strength2", "strength3"],
    "areas_for_improvement": ["area1", "area2", "area3", "area4"],
    "recommendations": [
        {{
            "category": "academic|technical|soft_skills|experience|interview_prep",
            "title": "Clear, actionable title",
            "description": "Detailed description of why this is important",
            "priority": 1-5,
            "actionable_steps": ["step1", "step2", "step3"],
            "estimated_timeline": "realistic timeline (e.g., '2-3 months', '4-6 weeks')",
            "resources": ["resource1", "resource2"]
        }}
    ],
    "personalized_message": "Encouraging, personalized message for the student with specific advice for their situation"
}}

Guidelines:
- Provide 4-6 specific recommendations
- Focus on the most impactful improvements first (higher priority)
- Consider the student's current level and background
- Include a mix of short-term (1-3 months) and medium-term (3-6 months) goals
- Provide specific, actionable steps rather than generic advice
- Include relevant online resources, courses, platforms, or tools
- Be encouraging while being realistic
- Tailor advice to their engineering stream and placement probability

Ensure the response is valid JSON that can be parsed.
"""

        user_message = UserMessage(text=prompt)
        response = await self.chat.send_message(user_message)
        
        return response
    
    def _structure_recommendations(
        self, 
        student_id: str, 
        recommendations_data: str, 
        profile: StudentProfile, 
        prediction: PlacementPrediction
    ) -> AIRecommendations:
        """Structure LLM response into recommendations model"""
        
        try:
            # Parse JSON response from LLM
            data = json.loads(recommendations_data)
            
            # Convert recommendations to Recommendation objects
            recommendations = []
            for rec_data in data.get('recommendations', []):
                try:
                    recommendation = Recommendation(
                        category=RecommendationCategory(rec_data['category']),
                        title=rec_data['title'],
                        description=rec_data['description'],
                        priority=rec_data['priority'],
                        actionable_steps=rec_data['actionable_steps'],
                        estimated_timeline=rec_data['estimated_timeline'],
                        resources=rec_data.get('resources', [])
                    )
                    recommendations.append(recommendation)
                except Exception as e:
                    logger.warning(f"Error parsing recommendation: {str(e)}")
                    continue
            
            return AIRecommendations(
                student_id=student_id,
                overall_assessment=data.get('overall_assessment', 'Analysis completed'),
                key_strengths=data.get('key_strengths', []),
                areas_for_improvement=data.get('areas_for_improvement', []),
                recommendations=recommendations,
                personalized_message=data.get('personalized_message', 'Keep working towards your goals!')
            )
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {str(e)}")
            logger.error(f"LLM Response: {recommendations_data}")
            return self._get_fallback_recommendations(student_id, prediction)
        except Exception as e:
            logger.error(f"Error structuring recommendations: {str(e)}")
            return self._get_fallback_recommendations(student_id, prediction)
    
    def _get_fallback_recommendations(self, student_id: str, prediction: PlacementPrediction) -> AIRecommendations:
        """Provide fallback recommendations when LLM fails"""
        
        # Basic rule-based recommendations based on prediction probability
        recommendations = []
        
        if prediction.probability < 0.4:
            # Low probability - focus on fundamentals
            recommendations.extend([
                Recommendation(
                    category=RecommendationCategory.academic,
                    title="Improve Academic Performance",
                    description="Focus on improving your CGPA and clearing any backlogs to strengthen your academic foundation.",
                    priority=5,
                    actionable_steps=[
                        "Attend all classes regularly",
                        "Form study groups with classmates",
                        "Seek help from professors during office hours",
                        "Clear any pending backlogs immediately"
                    ],
                    estimated_timeline="2-3 months",
                    resources=["University tutoring services", "Online study materials"]
                ),
                Recommendation(
                    category=RecommendationCategory.technical,
                    title="Build Strong Technical Foundation",
                    description="Develop core programming and technical skills relevant to your field.",
                    priority=4,
                    actionable_steps=[
                        "Learn at least 2 programming languages proficiently",
                        "Complete online coding courses",
                        "Practice coding problems daily",
                        "Build 2-3 substantial projects"
                    ],
                    estimated_timeline="3-4 months",
                    resources=["Coursera", "Udemy", "LeetCode", "HackerRank"]
                )
            ])
        elif prediction.probability < 0.7:
            # Medium probability - focus on specific improvements
            recommendations.extend([
                Recommendation(
                    category=RecommendationCategory.experience,
                    title="Gain Practical Experience",
                    description="Acquire hands-on experience through internships and projects to stand out from other candidates.",
                    priority=4,
                    actionable_steps=[
                        "Apply for internships in your field",
                        "Contribute to open source projects",
                        "Participate in hackathons",
                        "Complete certification courses"
                    ],
                    estimated_timeline="2-4 months",
                    resources=["LinkedIn", "Internshala", "GitHub", "AngelList"]
                ),
                Recommendation(
                    category=RecommendationCategory.interview_prep,
                    title="Enhance Interview Skills",
                    description="Prepare thoroughly for technical and HR interviews to convert opportunities into offers.",
                    priority=3,
                    actionable_steps=[
                        "Practice mock interviews weekly",
                        "Prepare answers for common HR questions",
                        "Solve technical interview problems",
                        "Improve your resume presentation"
                    ],
                    estimated_timeline="1-2 months",
                    resources=["InterviewBit", "GeeksforGeeks", "Pramp", "Career services"]
                )
            ])
        else:
            # High probability - fine-tuning and optimization
            recommendations.extend([
                Recommendation(
                    category=RecommendationCategory.soft_skills,
                    title="Refine Professional Skills",
                    description="Polish your communication and leadership skills to excel in interviews and workplace.",
                    priority=3,
                    actionable_steps=[
                        "Join public speaking clubs",
                        "Lead team projects",
                        "Practice elevator pitches",
                        "Network with industry professionals"
                    ],
                    estimated_timeline="1-2 months",
                    resources=["Toastmasters", "LinkedIn Learning", "Professional meetups"]
                ),
                Recommendation(
                    category=RecommendationCategory.interview_prep,
                    title="Master Interview Performance",
                    description="Perfect your interview skills to maximize success rate in placement drives.",
                    priority=4,
                    actionable_steps=[
                        "Research target companies thoroughly",
                        "Practice behavioral interview questions",
                        "Refine technical presentation skills",
                        "Optimize your professional online presence"
                    ],
                    estimated_timeline="3-4 weeks",
                    resources=["Company websites", "Glassdoor", "LinkedIn", "AngelList"]
                )
            ])
        
        return AIRecommendations(
            student_id=student_id,
            overall_assessment=f"Based on your current profile, you have a {prediction.probability:.1%} chance of placement. There are specific areas where targeted improvements can significantly boost your prospects.",
            key_strengths=[
                "Academic foundation",
                "Technical aptitude", 
                "Learning potential"
            ],
            areas_for_improvement=[
                "Technical skills depth",
                "Practical experience",
                "Interview preparation",
                "Professional networking"
            ],
            recommendations=recommendations,
            personalized_message="Your placement journey is a marathon, not a sprint. Focus on consistent improvement in the recommended areas, and you'll see significant progress in your placement prospects. Remember, every step you take towards improvement brings you closer to your goal!"
        )

# Global AI recommendation service instance  
ai_recommendation_service = AIRecommendationService()