# 📦 SmartBelongings – AI-Powered Personal Item Finder

## 1. Project Overview

SmartBelongings is a Python-based personal belongings management system that helps users remember where they have stored their everyday items.

Users can add their belongings, search for their locations, update locations, view location history, and interact with an NLP-based chatbot using natural-language questions.

## 2. Problem Statement

People often forget where they keep important belongings such as passports, wallets, keys, chargers, and documents.

Searching for these items can waste time and cause inconvenience.

SmartBelongings provides a simple digital solution to store item details and retrieve their locations whenever required.

## 3. Objectives

- Store personal belongings digitally.
- Search for items and retrieve their locations.
- Update item locations.
- Maintain location history.
- Understand basic natural-language queries.
- Provide an interactive chatbot.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| SQLite | Database management |
| NLP | Text preprocessing |
| Regular Expressions | Text cleaning |
| Rule-Based Intent Detection | Identify user requests |
| Python unittest | Automated testing |

## 5. Key Features

### 📦 Add Item
Store item name, category, location, and description.

### 🔍 Search Item
Find the current location of a stored belonging.

### 📍 Update Location
Change an item's location and save the previous and new locations.

### 🕒 Location History
View previously recorded location changes.

### 🤖 NLP-Based Chatbot
Ask questions such as:
- Where did I keep my passport?
- Find my charger.
- Show my wallet history.
- I lost my keys.

### 🗑️ Delete Item
Remove belongings that are no longer needed.

### 📊 Dashboard
View the total number of belongings and location updates.

## 6. Project Structure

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
│   ├── db_setup.py
│   └── belongings.db
│
├── tests/
│   ├── __init__.py
│   ├── test_nlp.py
│   ├── test_intent.py
│   └── test_chatbot.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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

## 8. Automated Testing

Python's unittest framework is used to verify important project components.

Run all test cases:

```bash
python -m unittest discover -s tests -v
```

### Testing Results

| Module | Test Cases |
|---|---:|
| NLP Preprocessing | 4 |
| Intent Detection | 6 |
| Chatbot | 5 |
| **Total** | **15** |

**Result:** All 15 automated tests passed successfully.

## 9. Future Enhancements

- Voice-based item search.
- User authentication and personalized accounts.
- Improved NLP understanding.
- Item reminders and notifications.
- Cloud database integration.

## 10. Conclusion

SmartBelongings demonstrates how Python, NLP techniques, Streamlit, and SQLite can be combined to build a practical personal belongings management application.

The project provides an easy way to store, search, update, and manage personal belongings through an interactive chatbot.

---

**Project:** SmartBelongings – AI-Powered Personal Item Finder  
**Domain:** Artificial Intelligence and Machine Learning