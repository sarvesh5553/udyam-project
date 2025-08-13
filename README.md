# 📌 Udyam Project - Full Stack Development Assignment

## 📖 Overview
This project is developed as part of the **Openbiz Full Stack Development Internship Assignment**.  
It consists of three main modules:

1. **Scraper** (Python + Selenium) → Scrapes required fields from the given website and stores them in `fields.json`.  
2. **Backend** (Python + FastAPI) → Serves API endpoints to access the scraped data.  
3. **Frontend** (Next.js + Tailwind CSS) → Displays the scraped data in a user-friendly interface.

---

## 📂 Folder Structure

```
udyam_project/
│   README.md                # Project documentation
│
├── scraper/                # Web scraper code
│   ├── scraper.py
│   ├── fields.json
│   └── requirements.txt
│
├── backend/                # FastAPI backend code
│   ├── main.py
│   ├── requirements.txt
│   └── test_validation.py
│
└── frontend/               # Next.js frontend code
    ├── package.json
    ├── next.config.js
    ├── tailwind.config.js
    └── app/
        ├── page.tsx
        ├── globals.css
        └── components/
            └── FormRenderer.tsx
```

---

## ⚙️ Setup & Run Instructions

### 1️⃣ Scraper Setup

The scraper will fetch the required fields and save them to `fields.json`.

```bash
cd scraper
python -m venv venv
venv\Scripts\activate   # For Windows
pip install -r requirements.txt
python scraper.py
```

> **Note:** Make sure you have Google Chrome installed.  
> The scraper will automatically save the data in `fields.json`.

---

### 2️⃣ Backend Setup

The backend is built using FastAPI.

```bash
cd backend
python -m venv venv
venv\Scripts\activate   # For Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

> The backend will start on: `http://127.0.0.1:8000`  
> If you visit `/` in your browser, you should see:  
> `{"message": "Backend is running"}`

---

### 3️⃣ Frontend Setup

The frontend is built with Next.js and Tailwind CSS.

```bash
cd frontend
npm install
npm run dev
```

> The frontend will start on: `http://localhost:3000`  
> Make sure the backend is running before starting the frontend.

---

### 🔗 Flow of the Project

1. Run the Scraper → generates `fields.json`.  
2. Run the Backend → serves API endpoints from the scraped data.  
3. Run the Frontend → fetches data from the backend and displays it.

---
### Setup Notes

- This project does **not** include virtual environments or `node_modules` to keep the size small.  
- After extracting the ZIP file, please run:

```bash
# For Python dependencies:
pip install -r scraper/requirements.txt
pip install -r backend/requirements.txt

# For frontend dependencies:
cd frontend
npm install

### 🛠 Requirements

- Python 3.10+  
- Node.js 18+  
- Google Chrome + Chromedriver  
- Internet connection (for scraper)

---

### 📝 Notes

- Always run the scraper before running the backend.  
- Ensure the backend is running before starting the frontend.  
- If you get any dependency errors, run:

```bash
pip install -r requirements.txt
npm install
```

---

### 👨‍💻 Author

Sarveshwar  
B.Tech (Information Technology)  
Email: sarveshb5553@gmail.com
