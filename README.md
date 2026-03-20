# AI Mental Health Companion 🧠💚

A full-stack, AI-powered mental health assistant that provides empathetic, real-time conversational support with mood tracking and personalized coping strategies.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Backend Setup](#backend-setup)
- [Frontend Setup](#frontend-setup)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Environment Variables](#environment-variables)
- [Deployment](#deployment)
- [Extra Features](#extra-features)

---

## ✨ Features

### Core Features
1. **User Authentication**: Secure login/signup with JWT tokens and bcrypt password hashing
2. **Real-time Chat Interface**: WhatsApp-like chat UI with message bubbles and timestamps
3. **AI Response System**: Empathetic, context-aware responses (OpenAI API or fallback)
4. **Mood Detection**: Sentiment analysis on user input (positive/neutral/negative)
5. **Mood Tracking Dashboard**: Visual pie chart of mood distribution
6. **Coping Strategies**: AI suggests breathing exercises, meditation, journaling
7. **Emergency Handling**: Detects distress keywords and provides crisis helpline info

### Optional Features (Implemented/Ready)
- Dark mode UI (Flutter MaterialApp supports it)
- Persistent token storage (SharedPreferences)
- Chat history with pagination
- User profile page

---

## 🛠️ Tech Stack

### Frontend
- **Flutter** (cross-platform mobile: iOS/Android/Web)
- **Dart** for logic and UI
- **http** package for API calls
- **fl_chart** for mood visualization (pie chart)
- **shared_preferences** for local token storage

### Backend
- **FastAPI** (Python async web framework)
- **SQLAlchemy** ORM for database
- **SQLite** for local storage
- **TextBlob** for sentiment analysis
- **OpenAI API** (optional) for advanced responses
- **JWT** for auth tokens
- **passlib** for password hashing (bcrypt)

### Database
- **SQLite** with two tables: `users` and `messages`

---

## 📁 Project Structure

```
AI-Mental-Health-Companion/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app, endpoints
│   │   ├── models.py            # SQLAlchemy User, Message models
│   │   ├── schemas.py           # Pydantic request/response schemas
│   │   ├── crud.py              # Create, Read functions
│   │   ├── database.py          # SQLAlchemy setup
│   │   └── utils.py             # Password, sentiment, AI response logic
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── flutter_app/
│   ├── lib/
│   │   ├── main.dart            # Entry point, navigation
│   │   ├── screens/
│   │   │   ├── login_page.dart
│   │   │   ├── chat_page.dart
│   │   │   ├── dashboard_page.dart
│   │   │   └── profile_page.dart
│   │   ├── services/
│   │   │   └── api_service.dart
│   │   └── widgets/
│   │       └── message_bubble.dart
│   ├── pubspec.yaml
│   └── README.md
│
└── README.md (this file)
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+ (for backend)
- Flutter 2.10+ (for frontend)
- Git

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env: set SECRET_KEY, optional OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000
```

Backend runs at `http://localhost:8000`

### Frontend

```bash
cd flutter_app
flutter pub get
flutter run  # on emulator/device
```

Navigate to Chat, Mood, or Profile using bottom navigation bar.

---

## 🔧 Backend Setup (Detailed)

### 1. Environment Setup

```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:
```
SECRET_KEY=your_super_secret_random_key_min_32_chars
OPENAI_API_KEY=sk-xxxxx  # Optional: get from https://platform.openai.com/api-keys
DATABASE_URL=sqlite:///./ai_companion.db
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

### 4. Run the Server

```bash
uvicorn app.main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` for interactive API docs (Swagger UI).

### 5. Database

SQLite database is auto-created in `backend/ai_companion.db` on first run. Tables: `users`, `messages`.

---

## 📱 Frontend Setup (Detailed)

### 1. Install Flutter

Follow: https://flutter.dev/docs/get-started/install

### 2. Create Flutter Project

```bash
cd flutter_app
flutter pub get
```

### 3. Update Backend URL

In `lib/main.dart`, line ~27:
```dart
api = ApiService(baseUrl: 'http://localhost:8000');  // For local dev
```

For production:
```dart
api = ApiService(baseUrl: 'https://your-backend-domain.com');
```

### 4. Run App

**On Android Emulator:**
```bash
flutter run
```

**On iOS Simulator:**
```bash
flutter run -d iPhone
```

**On Web:**
```bash
flutter run -d web-server
# Visit http://localhost:XXXX
```

---

## 🔌 API Endpoints

### **POST /signup**
Create a new user account.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "securepass123"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com"
}
```

---

### **POST /login**
Authenticate and get JWT token.

**Request (Form Data):**
```
username=user@example.com&password=securepass123
```

**Response:**
```json
{
  "access_token": "eyJ0eXAi...",
  "token_type": "bearer"
}
```

---

### **POST /chat**
Send message, get AI response with mood analysis.

**Request:**
```json
{
  "message": "I'm feeling overwhelmed with work."
}
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "message": "I'm feeling overwhelmed with work.",
  "response": "That sounds really tough. Work pressure can be exhausting. Would you like some breathing exercises or tips to manage stress?",
  "mood": "negative",
  "timestamp": "2026-03-18T10:30:00"
}
```

---

### **POST /analyze-mood**
Analyze sentiment of any text (no auth required for demo).

**Request:**
```json
{
  "text": "I'm so happy today!"
}
```

**Response:**
```json
{
  "polarity": 0.85,
  "mood": "positive"
}
```

---

### **GET /get-history**
Fetch all messages for the logged-in user.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "message": "I'm feeling sad.",
    "response": "I'm sorry you're feeling this way...",
    "mood": "negative",
    "timestamp": "2026-03-18T10:00:00"
  },
  ...
]
```

---

## 💾 Database Schema

### Users Table
```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  email VARCHAR UNIQUE NOT NULL,
  password VARCHAR NOT NULL
);
```

### Messages Table
```sql
CREATE TABLE messages (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL FOREIGN KEY,
  message TEXT NOT NULL,
  response TEXT NOT NULL,
  mood VARCHAR,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🔑 Environment Variables

**Backend (`backend/.env`):**

```env
# Security
SECRET_KEY=your_random_secret_key_32_chars_min

# Optional: OpenAI API (leave blank for fallback responses)
OPENAI_API_KEY=sk-xxxxx

# Database
DATABASE_URL=sqlite:///./ai_companion.db

# Auth token lifetime
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

**Frontend:**
- Backend URL hardcoded in `lib/main.dart` (can be moved to a config file)

---

## 🌐 Deployment

### Backend Deployment (Render.com example)

1. Push code to GitHub
2. Create new Web Service on Render
3. Connect GitHub repo
4. Set environment variables in Render dashboard
5. Deploy

Backend URL: `https://your-app.onrender.com`

### Frontend Deployment (Netlify)

**For Web:**
```bash
flutter build web
# Upload dist/web/ folder to Netlify (drag & drop or connect GitHub)
```

**For Mobile:**
- **iOS**: Build with Xcode, publish to App Store
- **Android**: Build APK, publish to Google Play Store

Update backend URL in Flutter app before building for production.

---

## 🎯 Extra Features (Optional)

### Implemented
- ✅ JWT Authentication
- ✅ Sentiment analysis (TextBlob)
- ✅ Chat history
- ✅ Mood dashboard (pie chart)
- ✅ Dark mode support (Flutter theme)
- ✅ Emergency keyword detection

### Ready to Add
- [ ] Voice input (speech-to-text): Add `speech_to_text` package
- [ ] Typing animation: Add animated_text_kit
- [ ] Daily mood reminders: Use `flutter_local_notifications`
- [ ] Coping strategy cards: Add more structured responses in utils.py
- [ ] User profile customization: Add preferences table to DB
- [ ] Firestore sync: Replace SQLite with Firebase

### Example: Add Voice Input

**Flutter:**
```bash
flutter pub add speech_to_text
```

```dart
import 'package:speech_to_text/speech_to_text.dart';
final SpeechToText speechToText = SpeechToText();
// Call speechToText.listen() on voice button press
```

---

## 🛡️ Security Notes

### Current Implementation
- ✅ Password hashing with bcrypt
- ✅ JWT token-based auth
- ✅ HTTPS ready (deploy with SSL)

### For Production
- [ ] Use `flutter_secure_storage` instead of SharedPreferences for token
- [ ] Implement refresh token rotation
- [ ] Add CORS restrictions
- [ ] Use environment-specific secrets
- [ ] Add rate limiting on login/signup
- [ ] Validate all inputs on backend
- [ ] Use HTTPS only
- [ ] Add API key rotation for OpenAI

---

## 🧪 Testing

### Backend Tests (with pytest)

```bash
pip install pytest pytest-asyncio
pytest app/
```

### Frontend Tests (with Flutter)

```bash
flutter test
```

---

## 📚 Learning Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Flutter Docs](https://flutter.dev/docs)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [TextBlob Sentiment](https://textblob.readthedocs.io/)
- [JWT Auth](https://pyjwt.readthedocs.io/)

---

## 🤝 Contributing

Feel free to fork, submit issues, and create pull requests to improve the project!

### Ideas for Contribution
- Add more coping strategy suggestions
- Improve AI response generation
- Add multi-language support
- Create more visualization options
- Optimize database queries
- Add user feedback system

---

## 📝 License

This project is open-source and available under the MIT License.

---

## ❓ FAQ

**Q: Can I use this for real therapy?**
A: No. This is a supportive companion, not a replacement for professional mental health care. Always consult a therapist or doctor.

**Q: How do I change the AI model?**
A: Replace the OpenAI API call in `utils.py` with your preferred model (e.g., Hugging Face, Anthropic, local LLM).

**Q: Is my data secure?**
A: In development: no. For production, use HTTPS, secure token storage, and follow security best practices.

**Q: Can I use the web version?**
A: Yes! Run `flutter run -d web-server` and deploy the built web folder.

---

## 🎉 Enjoy Building!

This project is a great starting point for mental health tech. Customize, extend, and make it your own. Remember to prioritize user safety and empathy in every feature.

**Happy coding! 💚**
