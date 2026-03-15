import React, { useContext, useState } from 'react';
import { Link, Navigate } from 'react-router-dom';
import { AppContext } from '../App';
import {
  Brain,
  Target,
  BookOpen,
  Code,
  Users,
  Briefcase,
  MessageCircle,
  Star,
  AlertCircle,
  CheckCircle,
  ArrowLeft,
  Download,
  Share2,
  Lightbulb,
  Clock,
  ExternalLink,
  BarChart3
} from 'lucide-react';

const ResultsPage = () => {
  const { appData } = useContext(AppContext);
  const [activeTab, setActiveTab] = useState('prediction');

  // Redirect if no prediction data
  if (!appData.predictionResult) {
    return <Navigate to="/predict" replace />;
  }

  const { prediction, ai_recommendations } = appData.predictionResult;
  const placementPercentage = Math.round(prediction.probability * 100);

  const getSuccessColor = (percentage) => {
    if (percentage >= 80) return 'text-green-600';
    if (percentage >= 60) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getSuccessBackground = (percentage) => {
    if (percentage >= 80) return 'bg-green-100 border-green-200';
    if (percentage >= 60) return 'bg-yellow-100 border-yellow-200';
    return 'bg-red-100 border-red-200';
  };

  const getSuccessMessage = (percentage) => {
    if (percentage >= 80) return 'Excellent placement prospects!';
    if (percentage >= 60) return 'Good placement chances with improvements';
    return 'Significant improvements needed';
  };

  const getCategoryIcon = (category) => {
    switch (category) {
      case 'academic': return BookOpen;
      case 'technical': return Code;
      case 'soft_skills': return Users;
      case 'experience': return Briefcase;
      case 'interview_prep': return MessageCircle;
      default: return Target;
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 5: return 'bg-red-100 text-red-800 border-red-200';
      case 4: return 'bg-orange-100 text-orange-800 border-orange-200';
      case 3: return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      case 2: return 'bg-blue-100 text-blue-800 border-blue-200';
      case 1: return 'bg-green-100 text-green-800 border-green-200';
      default: return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Your Placement Analysis</h1>
            <p className="text-gray-600">AI-powered insights and recommendations for your career success</p>
          </div>
          
          <div className="flex space-x-3">
            <button className="flex items-center px-4 py-2 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50">
              <Download className="h-4 w-4 mr-2" />
              Download Report
            </button>
            <button className="flex items-center px-4 py-2 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50">
              <Share2 className="h-4 w-4 mr-2" />
              Share
            </button>
            <Link
              to="/predict"
              className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
            >
              <ArrowLeft className="h-4 w-4 mr-2" />
              New Analysis
            </Link>
          </div>
        </div>

        {/* Placement Probability Card */}
        <div className={`rounded-2xl p-8 mb-8 border-2 ${getSuccessBackground(placementPercentage)}`}>
          <div className="text-center">
            <div className="flex items-center justify-center mb-4">
              <div className={`relative w-32 h-32 rounded-full border-8 ${getSuccessColor(placementPercentage).replace('text', 'border')} flex items-center justify-center`}>
                <div className={`text-4xl font-bold ${getSuccessColor(placementPercentage)}`}>
                  {placementPercentage}%
                </div>
              </div>
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Placement Probability</h2>
            <p className={`text-lg font-medium ${getSuccessColor(placementPercentage)}`}>
              {getSuccessMessage(placementPercentage)}
            </p>
            <p className="text-gray-600 mt-2">
              Confidence Interval: {Math.round(prediction.confidence_interval[0] * 100)}% - {Math.round(prediction.confidence_interval[1] * 100)}%
            </p>
            <div className="flex items-center justify-center mt-4 space-x-2">
              <Brain className="h-5 w-5 text-blue-600" />
              <span className="text-sm text-gray-600">Powered by {prediction.best_model} algorithm</span>
            </div>
          </div>
        </div>

        {/* Navigation Tabs */}
        <div className="flex space-x-1 mb-8 bg-gray-100 p-1 rounded-lg">
          {[
            { id: 'prediction', label: 'ML Analysis', icon: Brain },
            { id: 'recommendations', label: 'AI Recommendations', icon: Lightbulb },
            { id: 'models', label: 'Model Performance', icon: BarChart3 }
          ].map((tab) => {
            const IconComponent = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`
                  flex items-center space-x-2 px-6 py-3 rounded-md font-medium transition-colors flex-1 justify-center
                  ${activeTab === tab.id 
                    ? 'bg-white text-blue-600 shadow-sm' 
                    : 'text-gray-600 hover:text-gray-900'
                  }
                `}
              >
                <IconComponent className="h-4 w-4" />
                <span>{tab.label}</span>
              </button>
            );
          })}
        </div>

        {/* Tab Content */}
        {activeTab === 'prediction' && (
          <div className="space-y-8">
            {/* Feature Importance */}
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="text-xl font-bold text-gray-900 mb-4">Key Factors Affecting Your Placement</h3>
              <p className="text-gray-600 mb-6">These factors had the most influence on your placement prediction:</p>
              
              <div className="space-y-4">
                {prediction.feature_importance.slice(0, 8).map((feature, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <div className="flex-1">
                      <div className="flex items-center justify-between mb-1">
                        <span className="text-sm font-medium text-gray-900">{feature.description}</span>
                        <span className="text-sm text-gray-500">{(feature.importance_score * 100).toFixed(1)}%</span>
                      </div>
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div 
                          className="bg-blue-600 h-2 rounded-full"
                          style={{ width: `${feature.importance_score * 100}%` }}
                        />
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Strengths and Weaknesses */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div className="bg-white rounded-lg shadow p-6">
                <div className="flex items-center mb-4">
                  <CheckCircle className="h-6 w-6 text-green-600 mr-2" />
                  <h3 className="text-xl font-bold text-gray-900">Your Strengths</h3>
                </div>
                <ul className="space-y-3">
                  {ai_recommendations.key_strengths.map((strength, index) => (
                    <li key={index} className="flex items-start space-x-2">
                      <Star className="h-5 w-5 text-yellow-500 mt-0.5 flex-shrink-0" />
                      <span className="text-gray-700">{strength}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div className="bg-white rounded-lg shadow p-6">
                <div className="flex items-center mb-4">
                  <AlertCircle className="h-6 w-6 text-orange-600 mr-2" />
                  <h3 className="text-xl font-bold text-gray-900">Areas for Improvement</h3>
                </div>
                <ul className="space-y-3">
                  {ai_recommendations.areas_for_improvement.map((area, index) => (
                    <li key={index} className="flex items-start space-x-2">
                      <Target className="h-5 w-5 text-blue-500 mt-0.5 flex-shrink-0" />
                      <span className="text-gray-700">{area}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'recommendations' && (
          <div className="space-y-8">
            {/* AI Assessment */}
            <div className="bg-gradient-to-r from-blue-50 to-purple-50 rounded-lg p-6 border">
              <h3 className="text-xl font-bold text-gray-900 mb-4">AI Career Assessment</h3>
              <p className="text-gray-700 text-lg leading-relaxed">{ai_recommendations.overall_assessment}</p>
            </div>

            {/* Personalized Message */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center mb-4">
                <MessageCircle className="h-6 w-6 text-blue-600 mr-2" />
                <h3 className="text-xl font-bold text-gray-900">Personalized Guidance</h3>
              </div>
              <div className="bg-blue-50 rounded-lg p-4 border-l-4 border-blue-600">
                <p className="text-gray-700 italic">{ai_recommendations.personalized_message}</p>
              </div>
            </div>

            {/* Recommendations */}
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="text-xl font-bold text-gray-900 mb-6">Action Plan & Recommendations</h3>
              <div className="space-y-6">
                {ai_recommendations.recommendations
                  .sort((a, b) => b.priority - a.priority)
                  .map((rec, index) => {
                    const IconComponent = getCategoryIcon(rec.category);
                    return (
                      <div key={index} className="border border-gray-200 rounded-lg p-6">
                        <div className="flex items-start justify-between mb-4">
                          <div className="flex items-center space-x-3">
                            <div className="flex items-center justify-center w-10 h-10 bg-blue-100 rounded-lg">
                              <IconComponent className="h-5 w-5 text-blue-600" />
                            </div>
                            <div>
                              <h4 className="text-lg font-semibold text-gray-900">{rec.title}</h4>
                              <div className="flex items-center space-x-2 mt-1">
                                <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getPriorityColor(rec.priority)}`}>
                                  Priority {rec.priority}
                                </span>
                                <span className="flex items-center text-sm text-gray-500">
                                  <Clock className="h-4 w-4 mr-1" />
                                  {rec.estimated_timeline}
                                </span>
                              </div>
                            </div>
                          </div>
                        </div>
                        
                        <p className="text-gray-700 mb-4">{rec.description}</p>
                        
                        <div className="mb-4">
                          <h5 className="font-medium text-gray-900 mb-2">Action Steps:</h5>
                          <ul className="list-disc list-inside space-y-1 text-gray-700">
                            {rec.actionable_steps.map((step, stepIndex) => (
                              <li key={stepIndex}>{step}</li>
                            ))}
                          </ul>
                        </div>
                        
                        {rec.resources && rec.resources.length > 0 && (
                          <div>
                            <h5 className="font-medium text-gray-900 mb-2">Recommended Resources:</h5>
                            <div className="flex flex-wrap gap-2">
                              {rec.resources.map((resource, resourceIndex) => (
                                <span key={resourceIndex} className="inline-flex items-center px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm">
                                  <ExternalLink className="h-3 w-3 mr-1" />
                                  {resource}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>
                    );
                  })}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'models' && (
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-xl font-bold text-gray-900 mb-6">ML Model Performance Comparison</h3>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Model</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Accuracy</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Precision</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Recall</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">F1-Score</th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {prediction.model_performances
                    .sort((a, b) => b.f1_score - a.f1_score)
                    .map((model, index) => (
                      <tr key={index} className={model.model_name === prediction.best_model ? 'bg-blue-50' : ''}>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <div className="flex items-center">
                            <span className="text-sm font-medium text-gray-900">
                              {model.model_name.replace('_', ' ').toUpperCase()}
                            </span>
                            {model.model_name === prediction.best_model && (
                              <span className="ml-2 px-2 py-1 text-xs font-medium bg-blue-100 text-blue-800 rounded-full">
                                Best Model
                              </span>
                            )}
                          </div>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {(model.accuracy * 100).toFixed(1)}%
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {(model.precision * 100).toFixed(1)}%
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {(model.recall * 100).toFixed(1)}%
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {(model.f1_score * 100).toFixed(1)}%
                        </td>
                      </tr>
                    ))}
                </tbody>
              </table>
            </div>
            <div className="mt-4 text-sm text-gray-600">
              <p>* The best performing model ({prediction.best_model}) was used for your prediction.</p>
            </div>
          </div>
        )}

        {/* Next Steps */}
        <div className="bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg p-8 text-white text-center mt-8">
          <h3 className="text-2xl font-bold mb-4">Ready to Improve Your Chances?</h3>
          <p className="text-lg mb-6 opacity-90">
            Take action on these recommendations and come back to track your progress!
          </p>
          <Link
            to="/predict"
            className="inline-flex items-center px-6 py-3 bg-white text-blue-600 font-semibold rounded-lg hover:bg-gray-100 transition-colors"
          >
            Take Another Assessment
          </Link>
        </div>
      </div>
    </div>
  );
};

export default ResultsPage;