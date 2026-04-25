Mini-IAM & MFA Simulation Portal

A functional Identity and Access Management (IAM) simulation built to demonstrate modern authentication architecture, specifically focusing on Identity Lifecycles and Multi-Factor Authentication (MFA).

🛡️ Project Overview

This project was developed as a practical application of Cyber Security principles. it simulates a corporate identity portal where users are provisioned, authenticated via multi-step verification, and granted access based on their verified identity.

✨ Key Features

Identity Provisioning: User registration with secure password hashing using Bcrypt (One-way hashing).

Multi-Factor Authentication (MFA): Implementation of Time-based One-Time Passwords (TOTP) compatible with Google Authenticator and Authy.

Identity Lifecycle Management: Simulation of account creation, session validation, and secure termination (Logout).

Role-Based Access Control (RBAC): Logic placeholders for assigned user privileges (User vs. Admin).

Responsive Security UI: A clean, modern interface for a professional user experience.

🚀 Tech Stack

Backend: Python / Flask

Security: Flask-Bcrypt (Credential Protection), PyOTP (MFA Handshakes)

Database: SQLite (SQLAlchemy ORM)

Frontend: HTML5 / CSS3 (Jinja2 Templating)

📋 Installation & Setup

Clone the repository:

git clone [https://github.com/YOUR_USERNAME/mini-iam-portal.git](https://github.com/YOUR_USERNAME/mini-iam-portal.git)
cd mini-iam-portal


Set up Virtual Environment:

python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate


Install Dependencies:

pip install Flask Flask-SQLAlchemy Flask-Login Flask-Bcrypt pyotp


Run Application:

python app.py


Access: Navigate to http://127.0.0.1:5000 in your browser.

🧪 Testing the Simulation

Register: Create a new identity.

Setup MFA: Copy the "Secret Key" displayed after registration.

Authenticator App: Open Google Authenticator on your phone, select "Enter a setup key," and paste the secret.

Login: Use your credentials and the 6-digit code from your phone to gain access to the secure dashboard.
