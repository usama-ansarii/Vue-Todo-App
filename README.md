# 🌟 Vue.js Todo App

A Todo App built with **Vue 3**, **VeeValidate**, **Axios**, and **Vue Toastification**.  
Register, login, and manage your todos with a clean and responsive UI.

---

## 🚀 Features

- ✅ **User Signup & Login**  
- ✅ **Add, Update, Delete Todos**  
- ✅ **Form validation** using VeeValidate + Yup  
- ✅ **Axios** for API requests  
- ✅ **Toast notifications** with Vue Toastification  
- ✅ **Responsive design**  
- ✅ **Page navigation** with Vue Router  

---

## 🛠 Tech Stack

- **Frontend:** Vue 3, VeeValidate, Vue Router, Vue Toastification, SCSS  
- **Backend:** Python / FastAPI  
- **HTTP Client:** Axios  

---
<video src="https://raw.githubusercontent.com/usama-ansarii/Vue-Todo-App/main/Vue_todo_demo.webm" controls width="600"> </video> 
🎥 [Click here if the video doesn’t load](https://raw.githubusercontent.com/usama-ansarii/Vue-Todo-App/main/Vue_todo_demo.webm)|

## ⚙️ Setup

1. **Clone the repository**  
```bash
git clone <your-repo-url>
cd todo-app/frontend
npm install
Create a .env file in the frontend folder:

ini
Copy code
VUE_APP_API_BASE_URL=http://127.0.0.1:8000
Start the development server

bash
Copy code
npm run serve
Open in browser:
http://localhost:8080

📌 Usage
Signup
Go to /signup

Fill in username, email, and password

Submit to create your account

Login
Go to /login

Enter credentials

Redirects to Todo List

Add Todo
Go to /todos/add

Fill in title & description

Success notification appears

⚠️ Notes
Backend must have CORS enabled for local development

API endpoints are in /src/services/ApiRequest.js
