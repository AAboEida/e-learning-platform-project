
# E-Learning Platform

A modern **e-learning platform** built with **Django** that allows users to browse categories courses, enroll and make reviews. Features include user authentication, course management, lesson viewing, and integration with **Stripe** for payments.

---

## 📝 Table of Contents

- [Features](#-features)
- [Screenshots](#-screenshots)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)


---

## 🚀 Features

- Browse **categories** and **courses**
- View Categories, course details, lessons and reviews
- User registration & login via email
- Profile management
- Enroll in courses
- Access lessons only if enrolled
- Stripe integration for payments
- Tailwind CSS for responsive design
- Admin dashboard for course management

---

## 📸 Screenshots

<!-- Add your screenshots here -->
![Homepage](screenshots/Home.png)
![Courses](screenshots/courses.png)
![Enrollments](screenshots/enrollments.png)
![Course View](screenshots/lessons.png)


---

## 🛠 Technologies Used

- **Backend:** Django 6.0.3
- **Frontend:** HTML, CSS, Tailwind, Django Templates
- **Database:** PostgreSQL (or SQLite for development)
- **Authentication:** Django Auth
- **Payments:** Stripe
- **Other:** django-crispy-forms, crispy-tailwind

---

## ⚡ Installation

1. **Clone the repository:**:
   ```bash
   git clone https://github.com/your-username/e-learning-platform.git
   cd e-learning-platform
    ```
2. **Create virtual environment**:
    ```bash
    python -m venv venv
    ```
3. **Activate the virtual environment**:
    ```bash
    # On Linux/macOS
    source venv/bin/activate
    ```
4. **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
5. **Make migrations**:
    ```bash
    python manage.py makemigrations
    ```
6. **Apply migrations**:
    ```bash
    python manage.py migrate
    ```
7. **Create a superuser (for admin access)**:
    ```bash
    python manage.py createsuperuser
    ```
8. **Run the development server**:
    ```bash
    python manage.py runserver
    ```    
9. open your browser at : 
    ```bash
    http://127.0.0.1:8000/
    ```

   