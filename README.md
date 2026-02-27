# 🩺 AI Care Copilot

AI Care Copilot is a full-stack MERN-based healthcare assistant platform designed to help doctors manage cases, perform AI-based gene analysis, and track consultations efficiently.

---

## 🚀 Tech Stack

### 🔹 Frontend
- React (Vite)
- React Router
- Axios
- Tailwind CSS
- Framer Motion
- JWT Decode
- jsPDF

### 🔹 Backend
- Node.js
- Express.js
- MongoDB (Mongoose)
- JWT Authentication
- BcryptJS
- Multer (File Uploads)
- Nodemailer
- Axios (AI Service Communication)

---

## 📁 Project Structure
AI-CARE-COPILOT
│
├── backend
│ ├── AI_services
│ ├── config
│ ├── controllers
│ ├── middleware
│ ├── models
│ ├── routes
│ ├── services
│ ├── uploads
│ ├── server.js
│ └── package.json
│
├── frontend
│ ├── src
│ │ ├── assets
│ │ ├── components
│ │ ├── context
│ │ ├── data
│ │ ├── pages
│ │ │ ├── Auth
│ │ │ └── doctor
│ │ └── services
│ └── package.json


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/AI-CARE-COPILOT.git
cd AI-CARE-COPILOT

cd backend
npm install

## Create a .env file inside the backend folder and add:
PORT=5000
MONGO_URI=your_mongodb_connection_string
JWT_SECRET=your_secret_key
EMAIL_USER=your_email
EMAIL_PASS=your_email_password

## run
npm run dev
## run on 
http://localhost:5000

## Frontend Setup
cd frontend
npm install
npm run dev

## Frontend runs on:

http://localhost:5173