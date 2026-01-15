<a id="top"></a>

# Simple To do Application using Vue + Flask Framework

_A simple web application using MySQL database, Flask REST-API, and frontend development using vue framework._

<details>
<summary><strong>Table of Contents</strong></summary>

- [Application UI](#application-ui)
- [Key Features](#key-features)
- [Tech Stack (Requirements)](#tech-stack-requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Process](#process)
- [Future Work](#future-work)
- [Disclaimer](#disclaimer)
- [Contact](#contact)
- [License](#license)

</details>

---

# Application UI

<p align="center">
  <img src="src/assets/main-ui.png" alt="To do application" width="700"><br>
  <em>To Do application demo</em>
</p>

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Key Features

- **Database Syncronization**<br>Tasks added by the user is kept by the database as the user logins again
- **Simple Task Addition**<br>Adds tasks the simple way
- **Simple Task Editing**<br>Edit tasks the simple way
- **Task Filter**<br>Filters the tasks by the level of task importance
- **Task Importance**<br>Adds a importance level and move the most urgent to the top for prioritization.

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Tech Stack (Requirements)

```markdown
- python=3.12.2
- mysql=14.14
- node.js=22.14.0
- mysql-connector-python=9.3.0
```

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Installation

1. Clone the github repository using the command below in the command prompt/ terminal

```bash
git clone https://github.com/ReubenZSTechs/Simple-To-Do-Web-Application.git
```

2. Locate the folder

```bash
cd simple-to-do-web-application
```

3. Create the database using the `database.py` file

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Usage

1. Verify whether the node.js library is installed properly and has the correct version

```bash
node -v
```

2. If you haven't initialized the model

```text
streamlit run app.py
```

3. Run the `app.py` first in the terminal/ command prompt with your SQL password

```bash
python3 app.py {user_sql_password}
```

4. Run the web application using the command below in the terminal/ command prompt

```bash
vue run dev
```

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Project Structure

```text
├── node_modules/
├── public/
├── src/
│   └── assets/
│   └── components/
│       └── EditTaskForm.vue
│       └── LoginForm.vue
│       └── TaskForm.vue
│       └── TaskTable.vue
│   └── router/
│   └── views/
│       └── AddTaskView.vue
│       └── EditTaskView.vue
│       └── HomepageView.vue
│       └── LoginView.vue
│   └── App.vue
│   └── main.js
├── venv/
└── README.md
└── app.py
└── database.py
├── package.json/
├── vite.config.js/
└── index.html
└── jsconfig.json
```

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Process

1. Create the web UI using crazy eight method.
2. Develop the vue frontend using `npm create vue@latest` to get the template.
3. Develop the front end side.
4. Develop the back end side using FLASK REST API framework.
5. Test the application.

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

# Future Work

1. Enhance the UI so that it is more practical and user friendly
2. When deployed, use a rate limiter or debounce to prevent multiple inputs
3. Search bar feature to search the task related
4. Mobile Application Deployment for easier and faster use, preferably using Docker

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Disclaimer

This project is for **research and educational purposes only**.

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# Contact

Name : Reuben Zachary Susanto<br>
Contact : reuben.zachary.rz@gmail.com

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>

---

# License

Distributed under the MIT License. See `LICENSE` for more information

<div align="right">
  <a href="#top">Back to top ⬆</a>
</div>
