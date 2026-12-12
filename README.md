\# 🚀 Deadline Guardian AI



Deadline Guardian AI is an AI-powered student productivity application designed to help students organize tasks, manage deadlines, plan study schedules, and improve productivity.



\## ✨ Features



\- \*\*Dashboard:\*\* View tasks and productivity information.

\- \*\*Task Manager:\*\* Add, update, delete, and track tasks.

\- \*\*AI Study Planner:\*\* Generate personalized study plans using Google Gemini AI.

\- \*\*Reminders:\*\* Track upcoming, today's, and overdue deadlines.

\- \*\*Study Timer:\*\* Manage focused study sessions.

\- \*\*My Profile:\*\* Personalize student information and application preferences.

\- \*\*Custom Themes:\*\* Choose different application themes.



\## 🛠️ Technologies Used



\- Python

\- Streamlit

\- Google Gemini API

\- SQLite

\- HTML/CSS

\- Git and GitHub



\## 📁 Project Structure



```text

DeadlineGuardianAI/

│

├── app.py

├── database.py

├── gemini\_agent.py

├── dashboard\_page.py

├── planner\_page.py

├── profile\_page.py

├── reminder\_page.py

├── task\_manager\_page.py

├── timer\_page.py

├── styles.css

├── requirements.txt

├── screenshots/

└── README.md

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd DeadlineGuardianAI

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment



Windows:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure Gemini API Key



Set your API key as an environment variable in PowerShell:



```powershell

$env:GEMINI\_API\_KEY = "YOUR\_API\_KEY"

```



\### 6. Run the application



```bash

streamlit run app.py

```



\## 🗄️ Database



The application uses SQLite to store task information. The database and required tables are initialized automatically when the application starts.



\## 🔐 Security



API keys should be stored in environment variables and should never be committed to GitHub.



\## 👨‍💻 Author



\*\*Kandrathi Harshaupani\*\*
## 📸 Application Screenshots

### Dashboard
![Dashboard](screenshots/Screenshot%202026-06-23%20223620.png)

### Task Manager
![Task Manager](screenshots/Screenshot%202026-06-23%20223636.png)

### AI Study Planner
![AI Study Planner](screenshots/Screenshot%202026-06-23%20223652.png)

### Reminders
![Reminders](screenshots/Screenshot%202026-06-23%20223706.png)

### Study Timer
![Study Timer](screenshots/Screenshot%202026-06-23%20223720.png)

### User Profile
![User Profile](screenshots/Screenshot%202026-06-23%20223733.png)
