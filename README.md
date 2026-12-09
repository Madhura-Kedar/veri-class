# 🎓 VeriClass: AI Powered Attendance System

Take attendance in seconds using **face recognition** and **voice biometrics**. Teachers snap one class photo or run a quick voice roll-call, and VeriClass marks everyone automatically.

🔗 **Live App:** https://veri-class.streamlit.app/
🌐 **Landing Page:** https://veri-class-landing-page-48vm.vercel.app/
🎥 **Demo Video:** _add your link here_

---

## ✨ Features

- 📸 **Face ID Attendance:** recognizes every student from a single class photo
- 🎙️ **Voice ID Attendance:** students say "Present" one by one, and voice embeddings are matched against stored signatures
- 📱 **QR-Based Enrollment:** each course generates a unique QR code/link for instant student joining
- 🧑‍🏫 **Teacher Dashboard:** manage courses, rosters and attendance logs in one place
- 🧑‍🎓 **Student Dashboard:** track attendance percentage across all subjects
- 📊 **Records & Reports:** view confidence scores and download CSV reports
- 🔐 **Secure Auth:** login and cloud sync via Supabase

---

## 🧠 How It Works

**Face Attendance**
1. Student registers their face once, and a face encoding is generated and stored
2. Teacher uploads a class photo
3. Faces are detected and encoded, then matched against enrolled students
4. Matches are marked present with a confidence score

**Voice Attendance**
1. Student records a voice sample once, and a voice embedding is generated and stored
2. During roll-call, each student says "Present"
3. The clip is embedded and compared to stored embeddings
4. The best match above the threshold is marked present

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Frontend / App | Streamlit |
| Landing Page | Flask, HTML/CSS (hosted on Vercel) |
| Face Recognition | `face_recognition`, `dlib`, OpenCV |
| Voice Recognition | Resemblyzer, Librosa |
| Database & Auth | Supabase (PostgreSQL) |
| Language | Python |

---

## 📁 Project Structure

```
veri-class/
├── app.py                 # Streamlit entry point
├── pages/                 # Teacher & student screens
├── utils/                 # Face + voice processing helpers
├── screenshots/           # README images
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/veri-class.git
cd veri-class
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ `dlib` can be tricky to install, especially on Windows. You may need CMake and Visual Studio Build Tools.

### 4. Set up environment variables
Copy `.env.example` to `.env` and fill in:
```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
```

### 5. Run the app
```bash
streamlit run app.py
```

---

## ⚠️ Limitations

- Face accuracy drops in poor lighting, with masks, or at extreme angles
- Voice matching can be affected by background noise
- Voice ID is not spoof-proof, and liveness detection is a future goal

## 🔮 Future Improvements

- Liveness detection for face and voice
- Mobile-friendly UI
- Email/WhatsApp notifications for low attendance
- Multi-class and multi-teacher admin panel

---

## 🔒 Privacy

VeriClass stores face encodings and voice embeddings (numerical vectors) rather than raw images or audio. Data is stored in Supabase with authentication enabled. Always get consent from students before enrolling their biometrics.

---

## 👩‍💻 Author

**Madhura**
Computer Engineering Student | AI/ML

🔗 [LinkedIn](https://linkedin.com/in/your-profile) · 💻 [GitHub](https://github.com/your-username)
