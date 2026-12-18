# SnapClass 🎓

### AI-Powered Smart Attendance Management System

SnapClass is an AI-powered smart attendance management system that uses **Face Recognition and Voice Recognition** to simplify and automate classroom attendance.

The application provides dedicated dashboards for teachers and students, allowing teachers to manage subjects and attendance while students can enroll in subjects and track their attendance records.

## 🌐 Live Demo

🚀 **[Visit SnapClass – Open Live Website](https://snapclass-nw432quwuev547dcmduc9d.streamlit.app/)**

Try the deployed SnapClass application directly in your browser.

## ✨ Features

- **Face Recognition:** Identify students using facial embeddings.
- **Voice Recognition:** Identify students using voice embeddings.
- **Teacher Dashboard:** Manage subjects and take attendance.
- **Student Dashboard:** View enrolled subjects and attendance records.
- **Subject Management:** Create subjects and share enrollment codes.
- **Student Enrollment:** Join subjects using enrollment codes.
- **Attendance Reports:** Review and save attendance records.
- **Cloud Database:** Supabase integration for application data.
- **Interactive Interface:** User-friendly web application built with Streamlit.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Supabase | Cloud database |
| dlib | Facial detection and recognition |
| scikit-learn | Machine learning classification |
| Resemblyzer | Voice embedding generation |
| librosa | Audio processing |
| NumPy | Numerical computing |
| Pandas | Attendance data management |
| bcrypt | Password hashing |
| Pillow | Image processing |

## 📁 Project Structure

```text
SnapClass/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── src/
    ├── components/
    │   ├── dialog_add_photo.py
    │   ├── dialog_attendance_results.py
    │   ├── dialog_auto_enroll.py
    │   ├── dialog_create_subject.py
    │   ├── dialog_enroll.py
    │   ├── dialog_share_subject.py
    │   ├── dialog_voice_attendance.py
    │   ├── footer.py
    │   ├── header.py
    │   └── subject_card.py
    │
    ├── database/
    │   ├── config.py
    │   └── db.py
    │
    ├── pipelines/
    │   ├── face_pipeline.py
    │   └── voice_pipeline.py
    │
    ├── screens/
    │   ├── home_screen.py
    │   ├── teacher_screen.py
    │   └── student_screen.py
    │
    └── ui/
        └── base_layout.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/manthanbuilds/SnapClass.git
cd SnapClass
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

For macOS / Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Supabase

Create a `.env` file in the project root directory.

Add your Supabase credentials:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_publishable_key
```

For Streamlit Community Cloud, configure the same variables under:

**Manage App → Settings → Secrets**

Never commit your `.env` file or expose secret credentials.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🗄️ Database

SnapClass uses Supabase as its cloud database.

The application code currently expects the following tables:

- `teachers` – Teacher account information.
- `students` – Student profiles and biometric embeddings.
- `subjects` – Subject information and teacher associations.
- `subject_students` – Student enrollment records.
- `attendance_logs` – Attendance records and timestamps.

Database schema creation and access-control policies must be configured before database-backed features can operate.

## 🔐 Security and Privacy

SnapClass processes facial and voice biometric embeddings.

- Keep database credentials secure.
- Never upload `.env` files to GitHub.
- Configure Row Level Security (RLS) policies.
- Restrict access to student information and biometric data.
- Avoid using real student biometric data without appropriate security and consent.

## 🚀 Deployment

SnapClass is deployed using **Streamlit Community Cloud**.

**Live Application:**  
https://snapclass-nw432quwuev547dcmduc9d.streamlit.app/

## 🎯 Project Objective

The objective of SnapClass is to explore how Artificial Intelligence and Machine Learning can improve traditional classroom attendance systems through face recognition, voice recognition, and cloud-based attendance management.

## 👨‍💻 Author

**Manthan Barbudhe**

GitHub: [@manthanbuilds](https://github.com/manthanbuilds)

---

⭐ If you find SnapClass interesting, consider starring the repository!

**SnapClass — Making classroom attendance smarter with AI.**