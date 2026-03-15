import React, { useState, useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import { AppContext } from '../App';
import { useToast } from './ui/toast';
import axios from 'axios';
import {
  User,
  GraduationCap,
  Code,
  Users,
  Briefcase,
  MessageCircle,
  ChevronRight,
  ChevronLeft,
  Loader2,
  Sparkles
} from 'lucide-react';

const PredictionForm = () => {
  const { setAppData, API } = useContext(AppContext);
  const { addToast } = useToast();
  const navigate = useNavigate();
  
  const [currentStep, setCurrentStep] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState({
    // Basic Information
    name: '',
    email: '',
    age: 21,
    gender: 'male',
    stream: 'computer_science',
    
    // Academic Performance
    academic_performance: {
      cgpa: '',
      tenth_percentage: '',
      twelfth_percentage: '',
      backlogs: 0,
      current_semester: 6
    },
    
    // Technical Skills
    technical_skills: {
      programming_languages: [],
      frameworks: [],
      databases: [],
      tools: [],
      overall_rating: 5
    },
    
    // Soft Skills
    soft_skills: {
      communication: 5,
      leadership: 5,
      problem_solving: 5,
      teamwork: 5,
      time_management: 5
    },
    
    // Experience
    experience: {
      internships_count: 0,
      internship_duration_months: 0,
      projects_count: 0,
      hackathons_participated: 0,
      certifications_count: 0
    },
    
    // Interview Readiness
    interview_readiness: {
      mock_interviews_attended: 0,
      coding_test_score: null,
      resume_quality: 5,
      confidence_level: 5
    },
    
    // Additional
    extracurricular_activities: [],
    family_background: ''
  });

  const steps = [
    { title: 'Basic Info', icon: User, description: 'Personal details and background' },
    { title: 'Academics', icon: GraduationCap, description: 'Academic performance and grades' },
    { title: 'Technical Skills', icon: Code, description: 'Programming and technical abilities' },
    { title: 'Soft Skills', icon: Users, description: 'Communication and interpersonal skills' },
    { title: 'Experience', icon: Briefcase, description: 'Internships, projects and activities' },
    { title: 'Interview Prep', icon: MessageCircle, description: 'Interview readiness and confidence' }
  ];

  const updateFormData = (section, field, value) => {
    if (section) {
      setFormData(prev => ({
        ...prev,
        [section]: {
          ...prev[section],
          [field]: value
        }
      }));
    } else {
      setFormData(prev => ({
        ...prev,
        [field]: value
      }));
    }
  };

  const handleArrayInput = (section, field, value) => {
    const items = value.split(',').map(item => item.trim()).filter(item => item);
    updateFormData(section, field, items);
  };

  const handleSubmit = async () => {
    setIsLoading(true);
    try {
      // Validate required fields
      if (!formData.name || !formData.email || !formData.academic_performance.cgpa) {
        throw new Error('Please fill in all required fields');
      }

      // Convert string values to numbers where needed
      const processedData = {
        ...formData,
        age: parseInt(formData.age),
        academic_performance: {
          ...formData.academic_performance,
          cgpa: parseFloat(formData.academic_performance.cgpa),
          tenth_percentage: parseFloat(formData.academic_performance.tenth_percentage),
          twelfth_percentage: parseFloat(formData.academic_performance.twelfth_percentage),
          backlogs: parseInt(formData.academic_performance.backlogs),
          current_semester: parseInt(formData.academic_performance.current_semester)
        },
        technical_skills: {
          ...formData.technical_skills,
          overall_rating: parseInt(formData.technical_skills.overall_rating)
        },
        soft_skills: {
          communication: parseInt(formData.soft_skills.communication),
          leadership: parseInt(formData.soft_skills.leadership),
          problem_solving: parseInt(formData.soft_skills.problem_solving),
          teamwork: parseInt(formData.soft_skills.teamwork),
          time_management: parseInt(formData.soft_skills.time_management)
        },
        experience: {
          internships_count: parseInt(formData.experience.internships_count),
          internship_duration_months: parseInt(formData.experience.internship_duration_months),
          projects_count: parseInt(formData.experience.projects_count),
          hackathons_participated: parseInt(formData.experience.hackathons_participated),
          certifications_count: parseInt(formData.experience.certifications_count)
        },
        interview_readiness: {
          mock_interviews_attended: parseInt(formData.interview_readiness.mock_interviews_attended),
          coding_test_score: formData.interview_readiness.coding_test_score ? parseInt(formData.interview_readiness.coding_test_score) : null,
          resume_quality: parseInt(formData.interview_readiness.resume_quality),
          confidence_level: parseInt(formData.interview_readiness.confidence_level)
        }
      };

      console.log('Submitting data:', processedData);
      
      const response = await axios.post(`${API}/predict`, processedData);
      
      setAppData(prev => ({
        ...prev,
        predictionResult: response.data
      }));

      addToast({
        type: 'success',
        title: 'Prediction Complete!',
        description: 'Your placement analysis is ready.'
      });

      navigate('/results');
      
    } catch (error) {
      console.error('Prediction error:', error);
      addToast({
        type: 'error',
        title: 'Prediction Failed',
        description: error.response?.data?.detail || error.message || 'Something went wrong'
      });
    } finally {
      setIsLoading(false);
    }
  };

  const nextStep = () => {
    if (currentStep < steps.length - 1) {
      setCurrentStep(currentStep + 1);
    } else {
      handleSubmit();
    }
  };

  const prevStep = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1);
    }
  };

  const renderStepContent = () => {
    switch (currentStep) {
      case 0: // Basic Information
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Full Name *</label>
                <input
                  type="text"
                  value={formData.name}
                  onChange={(e) => updateFormData(null, 'name', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Enter your full name"
                  required
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Email Address *</label>
                <input
                  type="email"
                  value={formData.email}
                  onChange={(e) => updateFormData(null, 'email', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="your.email@example.com"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Age</label>
                <input
                  type="number"
                  min="17"
                  max="30"
                  value={formData.age}
                  onChange={(e) => updateFormData(null, 'age', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Gender</label>
                <select
                  value={formData.gender}
                  onChange={(e) => updateFormData(null, 'gender', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="male">Male</option>
                  <option value="female">Female</option>
                  <option value="other">Other</option>
                  <option value="prefer_not_to_say">Prefer not to say</option>
                </select>
              </div>

              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-2">Engineering Stream</label>
                <select
                  value={formData.stream}
                  onChange={(e) => updateFormData(null, 'stream', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="computer_science">Computer Science</option>
                  <option value="information_technology">Information Technology</option>
                  <option value="electronics_communication">Electronics & Communication</option>
                  <option value="mechanical">Mechanical</option>
                  <option value="civil">Civil</option>
                  <option value="electrical">Electrical</option>
                  <option value="chemical">Chemical</option>
                  <option value="other">Other</option>
                </select>
              </div>
            </div>
          </div>
        );

      case 1: // Academic Performance
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">CGPA (out of 10) *</label>
                <input
                  type="number"
                  step="0.01"
                  min="0"
                  max="10"
                  value={formData.academic_performance.cgpa}
                  onChange={(e) => updateFormData('academic_performance', 'cgpa', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="8.5"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">10th Grade Percentage</label>
                <input
                  type="number"
                  min="0"
                  max="100"
                  value={formData.academic_performance.tenth_percentage}
                  onChange={(e) => updateFormData('academic_performance', 'tenth_percentage', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="85.5"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">12th Grade Percentage</label>
                <input
                  type="number"
                  min="0"
                  max="100"
                  value={formData.academic_performance.twelfth_percentage}
                  onChange={(e) => updateFormData('academic_performance', 'twelfth_percentage', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="82.3"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Number of Backlogs</label>
                <input
                  type="number"
                  min="0"
                  max="10"
                  value={formData.academic_performance.backlogs}
                  onChange={(e) => updateFormData('academic_performance', 'backlogs', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Current Semester</label>
                <select
                  value={formData.academic_performance.current_semester}
                  onChange={(e) => updateFormData('academic_performance', 'current_semester', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  {[1,2,3,4,5,6,7,8].map(sem => (
                    <option key={sem} value={sem}>Semester {sem}</option>
                  ))}
                </select>
              </div>
            </div>
          </div>
        );

      case 2: // Technical Skills
        return (
          <div className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Overall Technical Rating (1-10)</label>
              <input
                type="range"
                min="1"
                max="10"
                value={formData.technical_skills.overall_rating}
                onChange={(e) => updateFormData('technical_skills', 'overall_rating', e.target.value)}
                className="w-full"
              />
              <div className="text-center text-lg font-semibold text-blue-600">{formData.technical_skills.overall_rating}/10</div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Programming Languages</label>
                <input
                  type="text"
                  onChange={(e) => handleArrayInput('technical_skills', 'programming_languages', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Python, Java, JavaScript (comma-separated)"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Frameworks & Libraries</label>
                <input
                  type="text"
                  onChange={(e) => handleArrayInput('technical_skills', 'frameworks', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="React, Django, Spring Boot (comma-separated)"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Databases</label>
                <input
                  type="text"
                  onChange={(e) => handleArrayInput('technical_skills', 'databases', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="MySQL, MongoDB, PostgreSQL (comma-separated)"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Tools & Technologies</label>
                <input
                  type="text"
                  onChange={(e) => handleArrayInput('technical_skills', 'tools', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Git, Docker, AWS (comma-separated)"
                />
              </div>
            </div>
          </div>
        );

      case 3: // Soft Skills
        return (
          <div className="space-y-6">
            {['communication', 'leadership', 'problem_solving', 'teamwork', 'time_management'].map((skill) => (
              <div key={skill}>
                <label className="block text-sm font-medium text-gray-700 mb-2 capitalize">
                  {skill.replace('_', ' ')} Skills (1-10)
                </label>
                <input
                  type="range"
                  min="1"
                  max="10"
                  value={formData.soft_skills[skill]}
                  onChange={(e) => updateFormData('soft_skills', skill, e.target.value)}
                  className="w-full"
                />
                <div className="text-center text-lg font-semibold text-blue-600">{formData.soft_skills[skill]}/10</div>
              </div>
            ))}
          </div>
        );

      case 4: // Experience
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Number of Internships</label>
                <input
                  type="number"
                  min="0"
                  value={formData.experience.internships_count}
                  onChange={(e) => updateFormData('experience', 'internships_count', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Total Internship Duration (months)</label>
                <input
                  type="number"
                  min="0"
                  value={formData.experience.internship_duration_months}
                  onChange={(e) => updateFormData('experience', 'internship_duration_months', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Number of Projects</label>
                <input
                  type="number"
                  min="0"
                  value={formData.experience.projects_count}
                  onChange={(e) => updateFormData('experience', 'projects_count', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Hackathons Participated</label>
                <input
                  type="number"
                  min="0"
                  value={formData.experience.hackathons_participated}
                  onChange={(e) => updateFormData('experience', 'hackathons_participated', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-2">Certifications Count</label>
                <input
                  type="number"
                  min="0"
                  value={formData.experience.certifications_count}
                  onChange={(e) => updateFormData('experience', 'certifications_count', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-2">Extracurricular Activities</label>
                <input
                  type="text"
                  onChange={(e) => handleArrayInput(null, 'extracurricular_activities', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Coding Club, Sports, Volunteering (comma-separated)"
                />
              </div>
            </div>
          </div>
        );

      case 5: // Interview Readiness
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Mock Interviews Attended</label>
                <input
                  type="number"
                  min="0"
                  value={formData.interview_readiness.mock_interviews_attended}
                  onChange={(e) => updateFormData('interview_readiness', 'mock_interviews_attended', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Coding Test Score (0-100)</label>
                <input
                  type="number"
                  min="0"
                  max="100"
                  value={formData.interview_readiness.coding_test_score || ''}
                  onChange={(e) => updateFormData('interview_readiness', 'coding_test_score', e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Leave blank if not taken"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Resume Quality (1-10)</label>
                <input
                  type="range"
                  min="1"
                  max="10"
                  value={formData.interview_readiness.resume_quality}
                  onChange={(e) => updateFormData('interview_readiness', 'resume_quality', e.target.value)}
                  className="w-full"
                />
                <div className="text-center text-lg font-semibold text-blue-600">{formData.interview_readiness.resume_quality}/10</div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Confidence Level (1-10)</label>
                <input
                  type="range"
                  min="1"
                  max="10"
                  value={formData.interview_readiness.confidence_level}
                  onChange={(e) => updateFormData('interview_readiness', 'confidence_level', e.target.value)}
                  className="w-full"
                />
                <div className="text-center text-lg font-semibold text-blue-600">{formData.interview_readiness.confidence_level}/10</div>
              </div>
            </div>
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Placement Prediction Analysis</h1>
          <p className="text-gray-600">Fill in your details to get AI-powered career guidance</p>
        </div>

        {/* Progress Steps */}
        <div className="mb-8">
          <div className="flex items-center justify-between">
            {steps.map((step, index) => {
              const IconComponent = step.icon;
              const isActive = index === currentStep;
              const isCompleted = index < currentStep;
              
              return (
                <div key={index} className="flex items-center">
                  <div className={`
                    flex items-center justify-center w-10 h-10 rounded-full
                    ${isActive ? 'bg-blue-600 text-white' : 
                      isCompleted ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-500'}
                  `}>
                    <IconComponent className="h-5 w-5" />
                  </div>
                  {index < steps.length - 1 && (
                    <div className={`w-8 h-1 mx-2 ${isCompleted ? 'bg-green-500' : 'bg-gray-200'}`} />
                  )}
                </div>
              );
            })}
          </div>
          <div className="mt-2">
            <div className="text-sm font-medium text-gray-900">{steps[currentStep].title}</div>
            <div className="text-sm text-gray-500">{steps[currentStep].description}</div>
          </div>
        </div>

        {/* Form Content */}
        <div className="bg-white rounded-lg shadow p-8 mb-8">
          {renderStepContent()}
        </div>

        {/* Navigation Buttons */}
        <div className="flex justify-between">
          <button
            onClick={prevStep}
            disabled={currentStep === 0}
            className={`
              flex items-center px-6 py-3 rounded-lg font-medium
              ${currentStep === 0 
                ? 'bg-gray-100 text-gray-400 cursor-not-allowed' 
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'}
            `}
          >
            <ChevronLeft className="h-5 w-5 mr-2" />
            Previous
          </button>

          <button
            onClick={nextStep}
            disabled={isLoading}
            className="flex items-center px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50"
          >
            {isLoading ? (
              <>
                <Loader2 className="h-5 w-5 mr-2 animate-spin" />
                Analyzing...
              </>
            ) : currentStep === steps.length - 1 ? (
              <>
                <Sparkles className="h-5 w-5 mr-2" />
                Get Prediction
              </>
            ) : (
              <>
                Next
                <ChevronRight className="h-5 w-5 ml-2" />
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
};

export default PredictionForm;