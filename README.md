# College Placement Prediction System (AI-Powered)

🚀 **A Research and Educational Tool for Career Path Analysis**

This project is a full-stack application that leverages Machine Learning and Large Language Models (LLMs) to provide students with placement probability scores and personalized career improvement recommendations.

---

## ⚖️ LEGAL DISCLAIMER

**FOR EDUCATIONAL AND RESEARCH PURPOSES ONLY.**
This software is provided "as is," without warranty of any kind. The author and contributors are **not responsible** for any decisions made based on the predictions of this tool. This is a predictive model based on historical data and does not guarantee actual job placement.

**Liability:** The author shall not be held liable for any damages, financial losses, or account suspensions arising from the use or misuse of this software, including but not limited to excessive API usage costs or non-compliance with third-party platform terms.

---

## 🛡️ User Responsibility & API Compliance

By using this software, you acknowledge and agree to the following:
1.  **API Keys:** You must provide your own API keys (e.g., Emergent AI, OpenAI, etc.).
2.  **Costs:** You are solely responsible for all costs incurred through the use of external APIs.
3.  **Terms of Service:** You must comply with the Terms of Service of all integrated API providers.
4.  **Data Privacy:** Ensure you do not upload sensitive personal data to public LLM endpoints.

---

## 🔒 Security Best Practices

This project is built with security in mind to prevent credential leaking:
*   **Environment Variables:** All sensitive data (API keys, Database URLs) is managed via `.env` files.
*   **Credential Protection:** The `.gitignore` file is configured to strictly exclude all environment files and secret keys.
*   **No Hardcoding:** API keys are never hardcoded into the source logic.

---

## 🛠️ Setup Instructions

### **Backend Setup**
1. Navigate to `backend/`
2. Create a `.env` file based on `.env.example`:
   ```env
   MONGO_URL="your_mongodb_uri"
   DB_NAME="placement_db"
   EMERGENT_LLM_KEY="your_actual_key_here"
   ```
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `uvicorn server:app --port 8001`

### **Frontend Setup**
1. Navigate to `frontend/`
2. Create a `.env` file:
   ```env
   REACT_APP_BACKEND_URL=http://127.0.0.1:8001
   ```
3. Install: `npm install`
4. Run: `npm start`

---

## 🎓 Branding & Attribution
**Powered by Emergent AI Integration.**
This project utilizes the `emergentintegrations` library for advanced career counseling logic. This is a legitimate integration designed for structured AI recommendations.
