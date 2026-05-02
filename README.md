# 🖨️ Xerox Shop Management System

A simple and efficient **Xerox Shop Management Web Application** built using **Python (Flask)**. This project helps manage printing services, track orders, and maintain shop records with ease.

---

## 🚀 Features

* 📄 Add and manage print/copy orders
* 💰 Calculate total cost automatically
* 🧾 Maintain records of customer requests
* 🗄️ Database integration using SQLite / PostgreSQL
* 🌐 Simple and responsive web interface

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Frontend:** HTML, CSS
* **Database:** SQLite / PostgreSQL
* **Deployment:** Gunicorn, Procfile (for cloud deployment)

---

## 📁 Project Structure

```
xerox_shop/
│
├── static/              # CSS, JS, Images
├── templates/           # HTML templates
├── app.py               # Main Flask application
├── shop.db              # Database file (SQLite)
├── requirements.txt     # Dependencies
├── Procfile             # Deployment configuration
└── README.md            # Project documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**

```bash
git clone https://github.com/anandkumarhemareddy-04/xerox-shop.git
cd xerox-shop
```

2. **Create virtual environment**

```bash
python -m venv venv
venv\Scripts\activate   # For Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Run the application**

```bash
python app.py
```

5. Open your browser and go to:

```
http://127.0.0.1:5000/
```

---

## 🧠 How It Works

* User enters details like number of pages, type of print, etc.
* System calculates cost automatically
* Data is stored in the database
* Admin/user can view and manage records

---

## 🌍 Deployment

This project is ready for deployment using:

* **Gunicorn**
* **Procfile (Heroku / Render compatible)**

---

## 📌 Future Enhancements

* 🔐 User authentication (login system)
* 📊 Dashboard with analytics
* 🧾 Invoice generation (PDF)
* ☁️ Cloud database integration

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit a pull request.

---

## 📄 License

This project is open-source and available under the **MIT License**.

---

## 👨‍💻 Author

**Anand Kumar Hemareddy**
GitHub: https://github.com/anandkumarhemareddy-04

---
