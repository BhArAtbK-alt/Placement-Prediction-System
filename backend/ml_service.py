import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import xgboost as xgb
import lightgbm as lgb
from catboost import CatBoostClassifier
import joblib
import json
from typing import Dict, List, Tuple, Any
import logging
from pathlib import Path
from models import StudentProfile, PlacementPrediction, ModelPerformance, FeatureImportance

logger = logging.getLogger(__name__)

class PlacementMLService:
    def __init__(self):
        self.models = {}
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_names = []
        self.is_trained = False
        self.model_performances = {}
        self.best_model_name = None
        
        # Initialize models
        self._initialize_models()
        
        # Generate and train on sample data
        self._generate_sample_data()
        self.train_models()
    
    def _initialize_models(self):
        """Initialize all ML models"""
        self.models = {
            'xgboost': xgb.XGBClassifier(
                objective='binary:logistic',
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                random_state=42
            ),
            'random_forest': RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42
            ),
            'logistic_regression': LogisticRegression(
                random_state=42,
                max_iter=1000
            ),
            'svm': SVC(
                kernel='rbf',
                probability=True,
                random_state=42
            ),
            'decision_tree': DecisionTreeClassifier(
                max_depth=8,
                random_state=42
            ),
            'lightgbm': lgb.LGBMClassifier(
                objective='binary',
                n_estimators=100,
                random_state=42,
                verbose=-1
            ),
            'catboost': CatBoostClassifier(
                iterations=100,
                random_state=42,
                verbose=False
            )
        }
    
    def _generate_sample_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate realistic sample data for training"""
        np.random.seed(42)
        
        data = []
        
        for i in range(n_samples):
            # Academic performance (higher CGPA increases placement probability)
            cgpa = np.random.normal(7.5, 1.2)
            cgpa = np.clip(cgpa, 4.0, 10.0)
            
            tenth_percentage = np.random.normal(80, 10)
            tenth_percentage = np.clip(tenth_percentage, 50, 100)
            
            twelfth_percentage = np.random.normal(75, 12)
            twelfth_percentage = np.clip(twelfth_percentage, 45, 100)
            
            backlogs = np.random.poisson(0.5)  # Most students have 0-1 backlogs
            backlogs = min(backlogs, 5)
            
            # Technical skills (CS/IT students typically have higher technical skills)
            stream = np.random.choice(['computer_science', 'information_technology', 
                                     'electronics_communication', 'mechanical', 'civil', 'electrical'])
            
            if stream in ['computer_science', 'information_technology']:
                technical_rating = np.random.normal(7, 1.5)
            else:
                technical_rating = np.random.normal(5.5, 1.8)
            technical_rating = np.clip(technical_rating, 1, 10)
            
            # Soft skills
            communication = np.random.normal(6.5, 1.5)
            communication = np.clip(communication, 1, 10)
            
            leadership = np.random.normal(6, 1.8)
            leadership = np.clip(leadership, 1, 10)
            
            problem_solving = np.random.normal(7, 1.5)
            problem_solving = np.clip(problem_solving, 1, 10)
            
            teamwork = np.random.normal(7.2, 1.3)
            teamwork = np.clip(teamwork, 1, 10)
            
            time_management = np.random.normal(6.8, 1.6)
            time_management = np.clip(time_management, 1, 10)
            
            # Experience
            internships_count = np.random.poisson(1.2)
            internships_count = min(internships_count, 5)
            
            projects_count = np.random.poisson(2.5)
            projects_count = min(projects_count, 10)
            
            hackathons_participated = np.random.poisson(0.8)
            hackathons_participated = min(hackathons_participated, 8)
            
            certifications_count = np.random.poisson(1.5)
            certifications_count = min(certifications_count, 8)
            
            # Interview readiness
            mock_interviews = np.random.poisson(2)
            mock_interviews = min(mock_interviews, 10)
            
            resume_quality = np.random.normal(6.5, 1.8)
            resume_quality = np.clip(resume_quality, 1, 10)
            
            confidence_level = np.random.normal(6.8, 1.5)
            confidence_level = np.clip(confidence_level, 1, 10)
            
            # Calculate placement probability based on features
            placement_score = (
                cgpa * 0.25 +
                (tenth_percentage / 10) * 0.1 +
                (twelfth_percentage / 10) * 0.1 +
                max(0, 5 - backlogs) * 0.1 +
                technical_rating * 0.15 +
                (communication + leadership + problem_solving + teamwork + time_management) / 5 * 0.1 +
                min(internships_count * 2, 10) * 0.1 +
                min(projects_count, 10) * 0.05 +
                min(hackathons_participated * 1.5, 10) * 0.03 +
                min(certifications_count, 8) * 0.02
            )
            
            # Add some noise and convert to probability
            placement_prob = 1 / (1 + np.exp(-0.8 * (placement_score - 5.5)))
            placement_prob += np.random.normal(0, 0.1)
            placement_prob = np.clip(placement_prob, 0, 1)
            
            # Final placement decision (threshold around 0.6)
            placed = 1 if placement_prob > 0.6 else 0
            
            data.append({
                'cgpa': cgpa,
                'tenth_percentage': tenth_percentage,
                'twelfth_percentage': twelfth_percentage,
                'backlogs': backlogs,
                'stream': stream,
                'technical_rating': technical_rating,
                'communication': communication,
                'leadership': leadership,
                'problem_solving': problem_solving,
                'teamwork': teamwork,
                'time_management': time_management,
                'internships_count': internships_count,
                'projects_count': projects_count,
                'hackathons_participated': hackathons_participated,
                'certifications_count': certifications_count,
                'mock_interviews': mock_interviews,
                'resume_quality': resume_quality,
                'confidence_level': confidence_level,
                'placed': placed
            })
        
        self.sample_data = pd.DataFrame(data)
        logger.info(f"Generated {len(self.sample_data)} sample records")
        logger.info(f"Placement rate: {self.sample_data['placed'].mean():.2%}")
        
        return self.sample_data
    
    def _prepare_features(self, df: pd.DataFrame) -> np.ndarray:
        """Prepare features for training"""
        # Encode categorical variables
        df_processed = df.copy()
        
        if 'stream' in df_processed.columns:
            if 'stream' not in self.label_encoders:
                self.label_encoders['stream'] = LabelEncoder()
                df_processed['stream_encoded'] = self.label_encoders['stream'].fit_transform(df_processed['stream'])
            else:
                df_processed['stream_encoded'] = self.label_encoders['stream'].transform(df_processed['stream'])
        
        # Select features
        feature_columns = [
            'cgpa', 'tenth_percentage', 'twelfth_percentage', 'backlogs',
            'stream_encoded', 'technical_rating', 'communication', 'leadership',
            'problem_solving', 'teamwork', 'time_management', 'internships_count',
            'projects_count', 'hackathons_participated', 'certifications_count',
            'mock_interviews', 'resume_quality', 'confidence_level'
        ]
        
        self.feature_names = feature_columns
        return df_processed[feature_columns].values
    
    def train_models(self):
        """Train all models on sample data"""
        if not hasattr(self, 'sample_data'):
            self._generate_sample_data()
        
        # Prepare features and target
        X = self._prepare_features(self.sample_data)
        y = self.sample_data['placed'].values
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train and evaluate each model
        best_score = 0
        
        for model_name, model in self.models.items():
            try:
                logger.info(f"Training {model_name}...")
                
                # Train model
                if model_name in ['xgboost', 'lightgbm', 'catboost', 'random_forest', 'decision_tree']:
                    # Tree-based models don't need scaling
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)
                    y_pred_proba = model.predict_proba(X_test)[:, 1]
                else:
                    # Scale for linear models and SVM
                    model.fit(X_train_scaled, y_train)
                    y_pred = model.predict(X_test_scaled)
                    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
                
                # Calculate metrics
                accuracy = accuracy_score(y_test, y_pred)
                precision = precision_score(y_test, y_pred, zero_division=0)
                recall = recall_score(y_test, y_pred, zero_division=0)
                f1 = f1_score(y_test, y_pred, zero_division=0)
                
                self.model_performances[model_name] = ModelPerformance(
                    model_name=model_name,
                    accuracy=accuracy,
                    precision=precision,
                    recall=recall,
                    f1_score=f1
                )
                
                # Track best model
                if f1 > best_score:
                    best_score = f1
                    self.best_model_name = model_name
                
                logger.info(f"{model_name} - Accuracy: {accuracy:.4f}, F1: {f1:.4f}")
                
            except Exception as e:
                logger.error(f"Error training {model_name}: {str(e)}")
        
        self.is_trained = True
        logger.info(f"Best model: {self.best_model_name} (F1: {best_score:.4f})")
    
    def _extract_features_from_profile(self, profile: StudentProfile) -> np.ndarray:
        """Extract features from student profile"""
        features = np.array([
            profile.academic_performance.cgpa,
            profile.academic_performance.tenth_percentage,
            profile.academic_performance.twelfth_percentage,
            profile.academic_performance.backlogs,
            self.label_encoders['stream'].transform([profile.stream.value])[0],
            profile.technical_skills.overall_rating,
            profile.soft_skills.communication,
            profile.soft_skills.leadership,
            profile.soft_skills.problem_solving,
            profile.soft_skills.teamwork,
            profile.soft_skills.time_management,
            profile.experience.internships_count,
            profile.experience.projects_count,
            profile.experience.hackathons_participated,
            profile.experience.certifications_count,
            profile.interview_readiness.mock_interviews_attended,
            profile.interview_readiness.resume_quality,
            profile.interview_readiness.confidence_level
        ]).reshape(1, -1)
        
        return features
    
    def predict_placement(self, profile: StudentProfile) -> PlacementPrediction:
        """Predict placement probability for a student"""
        if not self.is_trained:
            raise ValueError("Models not trained yet")
        
        # Extract features
        features = self._extract_features_from_profile(profile)
        
        # Get predictions from all models
        model_predictions = {}
        model_probabilities = {}
        
        for model_name, model in self.models.items():
            try:
                if model_name in ['xgboost', 'lightgbm', 'catboost', 'random_forest', 'decision_tree']:
                    # Tree-based models
                    prob = model.predict_proba(features)[0, 1]
                else:
                    # Scale for linear models and SVM
                    features_scaled = self.scaler.transform(features)
                    prob = model.predict_proba(features_scaled)[0, 1]
                
                model_predictions[model_name] = prob
                model_probabilities[model_name] = prob
                
            except Exception as e:
                logger.error(f"Error predicting with {model_name}: {str(e)}")
                model_predictions[model_name] = 0.5  # Default probability
        
        # Use best model's prediction
        best_probability = model_predictions.get(self.best_model_name, 0.5)
        
        # Calculate confidence interval (simplified)
        std_dev = np.std(list(model_predictions.values()))
        confidence_lower = max(0, best_probability - 1.96 * std_dev)
        confidence_upper = min(1, best_probability + 1.96 * std_dev)
        
        # Get feature importance
        feature_importance = self._get_feature_importance()
        
        return PlacementPrediction(
            student_id=profile.id,
            probability=best_probability,
            confidence_interval=[confidence_lower, confidence_upper],
            prediction_class="Placed" if best_probability > 0.6 else "Not Placed",
            best_model=self.best_model_name,
            model_performances=list(self.model_performances.values()),
            feature_importance=feature_importance
        )
    
    def _get_feature_importance(self) -> List[FeatureImportance]:
        """Get feature importance from the best model"""
        if not self.best_model_name:
            return []
        
        best_model = self.models[self.best_model_name]
        
        feature_descriptions = {
            'cgpa': 'Academic CGPA score',
            'tenth_percentage': '10th grade percentage',
            'twelfth_percentage': '12th grade percentage', 
            'backlogs': 'Number of backlogs (negative impact)',
            'stream_encoded': 'Engineering stream/branch',
            'technical_rating': 'Technical skills rating',
            'communication': 'Communication skills',
            'leadership': 'Leadership abilities',
            'problem_solving': 'Problem solving skills',
            'teamwork': 'Teamwork capabilities',
            'time_management': 'Time management skills',
            'internships_count': 'Number of internships',
            'projects_count': 'Number of projects completed',
            'hackathons_participated': 'Hackathons participated in',
            'certifications_count': 'Number of certifications',
            'mock_interviews': 'Mock interviews attended',
            'resume_quality': 'Resume quality rating',
            'confidence_level': 'Confidence level for interviews'
        }
        
        try:
            if hasattr(best_model, 'feature_importances_'):
                importances = best_model.feature_importances_
            else:
                # For models without feature importance, use coefficient magnitude
                if hasattr(best_model, 'coef_'):
                    importances = np.abs(best_model.coef_[0])
                else:
                    # Default equal importance
                    importances = np.ones(len(self.feature_names)) / len(self.feature_names)
            
            # Normalize importances
            importances = importances / importances.sum()
            
            feature_importance_list = []
            for i, (feature_name, importance) in enumerate(zip(self.feature_names, importances)):
                feature_importance_list.append(FeatureImportance(
                    feature_name=feature_name,
                    importance_score=float(importance),
                    description=feature_descriptions.get(feature_name, feature_name)
                ))
            
            # Sort by importance
            feature_importance_list.sort(key=lambda x: x.importance_score, reverse=True)
            
            return feature_importance_list[:10]  # Top 10 features
            
        except Exception as e:
            logger.error(f"Error getting feature importance: {str(e)}")
            return []

# Global ML service instance
ml_service = PlacementMLService()