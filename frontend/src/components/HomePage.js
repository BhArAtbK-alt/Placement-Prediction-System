import React, { useContext, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { AppContext } from '../App';
import axios from 'axios';
import { 
  GraduationCap, 
  TrendingUp, 
  Target, 
  Brain,
  BarChart3,
  ArrowRight,
  Sparkles,
  CheckCircle
} from 'lucide-react';

const HomePage = () => {
  const { API } = useContext(AppContext);
  const [analytics, setAnalytics] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const response = await axios.get(`${API}/analytics/overview`);
        setAnalytics(response.data);
      } catch (error) {
        console.error('Error fetching analytics:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchAnalytics();
  }, [API]);

  const features = [
    {
      icon: Brain,
      title: "AI-Powered Predictions",
      description: "Advanced machine learning models (XGBoost, Random Forest) with 98%+ accuracy",
      color: "bg-blue-100 text-blue-600"
    },
    {
      icon: Target,
      title: "Personalized Recommendations",
      description: "Get specific, actionable advice tailored to your profile and goals",
      color: "bg-green-100 text-green-600"
    },
    {
      icon: TrendingUp,
      title: "Comprehensive Analysis",
      description: "Evaluate academic performance, technical skills, experience, and soft skills",
      color: "bg-purple-100 text-purple-600"
    },
    {
      icon: Sparkles,
      title: "Career Guidance",
      description: "AI-generated career roadmap with timeline and resources",
      color: "bg-yellow-100 text-yellow-600"
    }
  ];

  const benefits = [
    "Predict placement probability with high accuracy",
    "Identify strengths and improvement areas",
    "Get personalized action plans with timelines",
    "Access curated learning resources",
    "Track your progress over time",
    "Receive AI-powered career guidance"
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Hero Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-12 pb-20">
        <div className="text-center mb-16">
          <div className="flex justify-center mb-6">
            <div className="flex items-center justify-center w-16 h-16 bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl">
              <GraduationCap className="h-8 w-8 text-white" />
            </div>
          </div>
          
          <h1 className="text-4xl md:text-6xl font-bold text-gray-900 mb-6">
            Predict Your
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600"> Placement Success</span>
          </h1>
          
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Leverage advanced AI and machine learning to analyze your profile, predict placement probability, 
            and receive personalized career guidance to boost your chances of landing your dream job.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-12">
            <Link
              to="/predict"
              className="inline-flex items-center px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold rounded-lg hover:from-blue-700 hover:to-purple-700 transition-all duration-200 shadow-lg hover:shadow-xl"
            >
              Start Prediction
              <ArrowRight className="ml-2 h-5 w-5" />
            </Link>
            
            <button className="inline-flex items-center px-6 py-4 border border-gray-300 text-gray-700 font-semibold rounded-lg hover:border-gray-400 transition-colors">
              View Sample Report
            </button>
          </div>

          {/* Stats */}
          {!isLoading && analytics && (
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-16">
              <div className="bg-white rounded-lg p-6 shadow-sm border">
                <div className="text-3xl font-bold text-blue-600 mb-2">{analytics.total_students}</div>
                <div className="text-gray-600">Students Analyzed</div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm border">
                <div className="text-3xl font-bold text-green-600 mb-2">{analytics.total_predictions}</div>
                <div className="text-gray-600">Predictions Made</div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm border">
                <div className="text-3xl font-bold text-purple-600 mb-2">
                  {(analytics.average_placement_probability * 100).toFixed(0)}%
                </div>
                <div className="text-gray-600">Avg. Success Rate</div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm border">
                <div className="text-3xl font-bold text-yellow-600 mb-2">98%</div>
                <div className="text-gray-600">Model Accuracy</div>
              </div>
            </div>
          )}
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-20">
          {features.map((feature, index) => {
            const IconComponent = feature.icon;
            return (
              <div key={index} className="bg-white rounded-xl p-6 shadow-sm border hover:shadow-md transition-shadow">
                <div className={`inline-flex items-center justify-center w-12 h-12 rounded-lg mb-4 ${feature.color}`}>
                  <IconComponent className="h-6 w-6" />
                </div>
                <h3 className="text-lg font-semibold text-gray-900 mb-2">{feature.title}</h3>
                <p className="text-gray-600">{feature.description}</p>
              </div>
            );
          })}
        </div>

        {/* How It Works */}
        <div className="text-center mb-20">
          <h2 className="text-3xl font-bold text-gray-900 mb-12">How It Works</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-blue-100 text-blue-600 rounded-full mx-auto mb-4 text-xl font-bold">1</div>
              <h3 className="text-xl font-semibold mb-2">Enter Your Profile</h3>
              <p className="text-gray-600">Fill in your academic performance, technical skills, experience, and other relevant details</p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-green-100 text-green-600 rounded-full mx-auto mb-4 text-xl font-bold">2</div>
              <h3 className="text-xl font-semibold mb-2">AI Analysis</h3>
              <p className="text-gray-600">Our advanced ML models analyze your profile across multiple dimensions and algorithms</p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-purple-100 text-purple-600 rounded-full mx-auto mb-4 text-xl font-bold">3</div>
              <h3 className="text-xl font-semibold mb-2">Get Insights</h3>
              <p className="text-gray-600">Receive placement probability, recommendations, and a personalized action plan</p>
            </div>
          </div>
        </div>

        {/* Benefits Section */}
        <div className="bg-white rounded-2xl p-8 shadow-sm border mb-20">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
            <div>
              <h2 className="text-3xl font-bold text-gray-900 mb-6">What You'll Get</h2>
              <ul className="space-y-4">
                {benefits.map((benefit, index) => (
                  <li key={index} className="flex items-start space-x-3">
                    <CheckCircle className="h-6 w-6 text-green-500 mt-0.5 flex-shrink-0" />
                    <span className="text-gray-700">{benefit}</span>
                  </li>
                ))}
              </ul>
            </div>
            <div className="text-center">
              <div className="bg-gradient-to-br from-blue-50 to-purple-50 rounded-xl p-8">
                <BarChart3 className="h-24 w-24 text-blue-600 mx-auto mb-4" />
                <h3 className="text-xl font-semibold text-gray-900 mb-2">Comprehensive Analysis</h3>
                <p className="text-gray-600">Get detailed insights into every aspect of your placement readiness</p>
              </div>
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="text-center bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl p-12 text-white">
          <h2 className="text-3xl font-bold mb-4">Ready to Boost Your Placement Chances?</h2>
          <p className="text-xl mb-8 opacity-90">Join thousands of students who have improved their career prospects with our AI-powered guidance.</p>
          <Link
            to="/predict"
            className="inline-flex items-center px-8 py-4 bg-white text-blue-600 font-semibold rounded-lg hover:bg-gray-100 transition-colors shadow-lg"
          >
            Get Started Now
            <ArrowRight className="ml-2 h-5 w-5" />
          </Link>
        </div>
      </div>
    </div>
  );
};

export default HomePage;