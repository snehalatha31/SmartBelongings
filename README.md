# 📦 SmartBelongings – AI-Powered Personal Item Finder

## 1. Project Overview

SmartBelongings is a Python-based personal belongings management application that helps users remember where they have stored their everyday items.

Users can register, log in, add belongings, search for their locations, update locations, view location history, and interact with an NLP-based chatbot using natural-language questions.

The application provides personalized accounts so that each user can securely manage their own belongings.

## 2. Problem Statement

People often forget where they keep important belongings such as passports, wallets, keys, chargers, and documents.

Searching for these items can waste time and cause inconvenience.

SmartBelongings provides a digital solution to store item details and retrieve their locations whenever required.

## 3. Objectives

- Digitally manage personal belongings.
- Provide secure user registration and login.
- Search for items and retrieve their current locations.
- Update item locations.
- Maintain location history.
- Process basic natural-language queries.
- Provide an interactive chatbot.
- Maintain separate belongings data for each user.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive user interface |
| SQLite | Database management |
| NLP | Text preprocessing |
| Regular Expressions | Text cleaning |
| Rule-Based Intent Detection | Identify user requests |
| PBKDF2-HMAC-SHA256 | Password hashing |
| Python unittest | Automated testing |
| Git and GitHub | Version control |

## 5. Key Features

### 🔐 User Authentication
- New user registration.
- Existing user login.
- Password hashing for secure storage.
- Separate belongings data for each user.

### 📦 Add Item
Store item name, category, location, and description.

### 🔍 Search Item
Find the current location of a stored belonging.

### 📍 Update Location
Change an item's location and save its previous and new locations.

### 🕒 Location History
View previously recorded location changes.

### 🤖 NLP-Based Chatbot
Interact with the chatbot using natural-language questions.

Example queries:
- Where did I keep my passport?
- Find my charger.
- Show my wallet history.
- I lost my keys.
- Move my wallet.

### 🗑️ Delete Item
Remove belongings that are no longer needed.

### 📊 Dashboard
View the total number of belongings and location updates.

## 6. Project Architecture

The project follows a modular architecture:

- **Frontend:** Streamlit interface and CSS styling.
- **Backend:** Authentication and belongings management operations.
- **AI Engine:** Text preprocessing, intent detection, and chatbot responses.
- **Database:** SQLite database for storing user and belongings information.
- **Testing:** Automated unit tests using Python unittest.

## 7. Project Structure

```text
SmartBelongings/
│
├── frontend/
│   ├── home.py
│   ├── dashboard.py
│   ├── chatbot_ui.py
│   └── static/
│       └── style.css
│
├── backend/
│   ├── add_item.py
│   ├── auth.py
│   ├── search_item.py
│   ├── update_item.py
│   └── history.py
│
├── ai_engine/
│   ├── chatbot.py
│   ├── nlp_processor.py
│   └── intent_detection.py
│
├── database/
│   ├── db_connection.py
│   └── db_setup.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_chatbot.py
│   ├── test_intent.py
│   └── test_nlp.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/snehalatha31/SmartBelongings.git
```

### Step 2: Navigate to the project folder

```bash
cd SmartBelongings
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment (Windows)

```powershell
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Initialize the database

```bash
python -m database.db_setup
```

### Step 7: Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

Register a new account and log in to start managing your belongings.

## 9. Security

- Passwords are stored as salted PBKDF2-HMAC-SHA256 hashes instead of plain text.
- Database queries use parameterized SQL.
- User-specific database queries prevent users from accessing other users' belongings.
- SQLite database files and local backups are excluded from GitHub using `.gitignore`.

## 10. Automated Testing

Python's unittest framework is used to verify the application's important components.

Run all test cases:

```bash
python -m unittest discover -s tests -v
```

### Testing Results

| Module | Test Cases |
|---|---:|
| Authentication | 9 |
| Chatbot | 5 |
| Intent Detection | 6 |
| NLP Preprocessing | 4 |
| **Total** | **24** |

**Result:** All 24 automated tests passed successfully.

## 11. Future Enhancements

- Voice-based item search.
- Improved natural-language understanding.
- Item reminders and notifications.
- Cloud database integration.
- Mobile application support.

## 12. Conclusion

SmartBelongings demonstrates how Python, NLP techniques, Streamlit, and SQLite can be combined to develop a practical personal belongings management application.

It provides user authentication, personalized item management, location tracking, and an interactive chatbot to make finding stored belongings easier.

---

**Project:** SmartBelongings – AI-Powered Personal Item Finder  
**Domain:** Artificial Intelligence and Machine Learning  
**Developed Using:** Python and Streamlit