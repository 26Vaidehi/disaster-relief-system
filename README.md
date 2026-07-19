# 🆘 Disaster Relief & Emergency Response System

A real-time disaster response platform built with Django that connects victims, volunteers, NGOs, and authorities using location-aware resource allocation — replacing scattered WhatsApp messages and phone calls with a centralized system.

**🔗 Live Demo:** [26vaidehi.pythonanywhere.com/accounts/login/](https://26vaidehi.pythonanywhere.com/accounts/login/)

---

## 📖 About

During disasters like floods, earthquakes, fires, or landslides, coordination is chaotic — victims don't know where the nearest shelter is, volunteers don't know who needs help first, NGOs don't know where to send supplies, and authorities have no unified view of the situation. This platform centralizes the entire response workflow into one system with four distinct user roles.

## ✨ Features

### 👤 Victim
- Register and log in
- Submit help requests with disaster type, description, and an optional photo
- Auto-capture live GPS location when requesting help
- Track rescue status in real time
- Find the nearest shelter on an interactive map, sorted by distance
- View live location of the assigned volunteer en route

### 🚑 Volunteer
- Register and get verified by an admin before accessing features
- View all pending help requests with location and weather conditions
- Accept a request and get assigned to it
- Broadcast live location to the victim while en route
- Mark a rescue as resolved

### 🏢 NGO
- Register and get approved by an admin
- Add temporary shelters with live GPS location and capacity
- Add food and medical supplies, optionally linked to a shelter

### 👮 Admin / Authority
- Custom dashboard (separate from Django's default admin panel)
- Verify/approve pending volunteers and NGOs
- View all help requests across the platform with live status
- Full access to Django's built-in admin panel for raw data management

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Backend | Django 6.0 | Batteries-included framework — auth, ORM, and admin out of the box |
| Database | SQLite (dev) | Zero-config, file-based, ideal for development |
| Maps | Leaflet.js + OpenStreetMap | Free, no billing required, fully interactive |
| Live Tracking | HTTP polling (`setInterval` + `fetch`) | Near-real-time location updates without the complexity of WebSockets |
| Weather | OpenWeatherMap API | Live conditions at each request's location |
| Styling | Custom CSS (no framework) | Full control over the "Emergency Dispatch Console" visual theme |
| Deployment | PythonAnywhere | Free, beginner-friendly, always-on hosting for Django |
| Static Files | WhiteNoise | Efficient static file serving in production |
| Config | python-decouple | Keeps secrets out of source control via `.env` |

## 🏗️ Project Structure

```
disaster-relief-system/
├── accounts/       # Custom User model (4 roles), auth, dashboards
├── emergency/      # Help requests, volunteer assignment, live tracking
├── resources/      # Shelters, supplies, nearest-shelter map
├── templates/       # Shared base template (navbar, global styling)
├── disaster_relief/ # Project settings, root URLs
└── requirements.txt
```

## 🚀 Running Locally

```bash
# Clone the repository
git clone https://github.com/26Vaidehi/disaster-relief-system.git
cd disaster-relief-system

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Create a .env file in the project root with:
# SECRET_KEY=your-secret-key
# DEBUG=True
# OPENWEATHER_API_KEY=your-openweathermap-key

# Run migrations
python manage.py migrate

# Create an admin account
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/accounts/register/` to create an account.

## 🗺️ Roadmap

- [ ] Real-time chat between victims and volunteers (Django Channels)
- [ ] Offline-first support (PWA with background sync)
- [ ] SMS fallback for areas with no internet access
- [ ] REST API layer (Django REST Framework) for a future mobile app

## 📄 License

This project was built as a learning project for exploring Django from the ground up.
