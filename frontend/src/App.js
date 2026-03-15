import React, { useState, useEffect } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import axios from "axios";

// Import components
import HomePage from "./components/HomePage";
import PredictionForm from "./components/PredictionForm";
import ResultsPage from "./components/ResultsPage";
import AnalyticsPage from "./components/AnalyticsPage";
import Header from "./components/Header";
import { ToastProvider } from "./components/ui/toast";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Context for sharing data across components
export const AppContext = React.createContext();

function App() {
  const [appData, setAppData] = useState({
    predictionResult: null,
    studentProfiles: [],
    isLoading: false,
    error: null
  });

  // Test API connection on app load
  useEffect(() => {
    const testConnection = async () => {
      try {
        const response = await axios.get(`${API}/health`);
        console.log("API Connection Status:", response.data);
      } catch (error) {
        console.error("API connection failed:", error);
        setAppData(prev => ({
          ...prev,
          error: "Failed to connect to backend API"
        }));
      }
    };

    testConnection();
  }, []);

  return (
    <ToastProvider>
      <AppContext.Provider value={{ appData, setAppData, API }}>
        <div className="App min-h-screen bg-gray-50">
          <BrowserRouter>
            <Header />
            <Routes>
              <Route path="/" element={<HomePage />} />
              <Route path="/predict" element={<PredictionForm />} />
              <Route path="/results" element={<ResultsPage />} />
              <Route path="/analytics" element={<AnalyticsPage />} />
            </Routes>
          </BrowserRouter>
        </div>
      </AppContext.Provider>
    </ToastProvider>
  );
}

export default App;