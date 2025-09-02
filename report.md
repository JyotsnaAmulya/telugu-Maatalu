
# 📖 తెలుగు మాటలు – AI-Powered Corpus Collection Engine  

## 1. Team Information  
**Team Name:** తెలుగు మాటలు (Telugu Maatalu)  
**Project Theme:** Preservation of Cultural Heritage through Regional Knowledge  

**Team Members:**  
| Name               | Role      | College |
|------------------  |-----------|---------|
| B.Jyotsna Amulya   | Developer | AVIH    |
| G.Sai Sri Rami     | Developer | AVIH    |
| Teja Sri Gorle     | Developer | AVIH    |
| Sowbhagya Penmatcha| Developer | AVIH    |
| Asritha Chilkuri   | Developer | AVIH    |

---

## 2. Application Overview (MVP Scope)  

**App Title:** తెలుగు మాటలు –   

### 🛑 Problem Statement  
  India’s rich cultural and linguistic heritage—especially local proverbs, stories, and idioms—is vanishing from daily usage and not preserved in digital formats. Most datasets and AI models miss this hyperlocal, informal, and culturally rich content.



### ✅ Solution  
An open, community-driven Streamlit platform to:  
- Upload traditional content in **text, audio, and images**  
- Add **dynamic cultural knowledge entries** (proverbs, folk tales, idioms, songs)  
- Record contributions in **Telugu**  
  

### 🎯 MVP Goals  
✅  MVP Features 
        Features                                         Description
1. Telugu Text Submission                Users can type a proverb, idiom, or folk story in Telugu
2. Metadata Input                        Optional dropdowns: Type (Proverb /stories / Idioms,   Songs)                           
3. Minimal, Mobile-Friendly UI            Clean Streamlit layout that works on phones and low-end devices
4. Lightweight Design (Offline-friendly)  Minimal media, fast loading, optimized for low bandwidth
5. Data Storage (Mongo DB Atlas)          Submissions stored in a structured format for future processing

6. Deployment on Hugging Face Spaces        Publicly accessible app without login



## 📐 Technical Architecture – Telugu Maatalu

## 1. Frontend

Technology: Streamlit

Role: Provides an interactive UI for users to:

        Upload text, audio, and images (corpus data).

        Enter metadata (user name, language, category).

        View confirmation messages and stored entries.

## 2. Backend Services

  Technology: Python (Streamlit)
 

## 5. Folder Structure

TELUGU MAATALU/
│── __pycache__/        # Auto-generated cache files by Python
│── venv/               # Virtual environment folder
│── .env                # Environment variables (API keys, DB URL, etc.)
│── app.py              # Main Streamlit app file
│── db_connection.py    # Database connection logic
│── db_functions.py     # Functions to interact with DB
│── README.MD           # Project documentation
│── report.md           # Project report


 

