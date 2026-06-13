# OmniSight — AI Security Operations Center

OmniSight is a next-generation, real-time Security Information and Event Management (SIEM) and SOC dashboard. Built with a premium, glassmorphism dark-mode UI, it provides security analysts with a comprehensive, real-time overview of network threats, incidents, and security analytics.

## ✨ Features

- **Real-Time Event Monitoring**: Live feed of security events, login attempts, and system anomalies.
- **AI Threat Intelligence**: Automated correlation and threat detection for suspicious behavior.
- **Dynamic Analytics**: Live updating line and bar charts (powered by Chart.js) visualizing attack frequency and severity.
- **Interactive Cyber UI**: Custom-built animated SVG shield logo, reactive particle background, and glowing glassmorphic components.
- **Incident Response Tracking**: Kanban-style timeline and MITRE ATT&CK integration for active threats.
- **Automated Rule Engine**: Toggleable security rules (e.g., SSH Brute Force, SQL Injection, Malware Hash detection).

## 🚀 Getting Started

To launch the OmniSight frontend:

1. Open the project folder.
2. Navigate to `frontend/index.html`.
3. Open `index.html` directly in any modern web browser (Chrome, Edge, Firefox, Safari).

*Note: For live data streaming, ensure the local backend API server is running on `http://127.0.0.1:5000`.*

## 🛠️ Tech Stack

- **Frontend Core**: HTML5, CSS3 (Vanilla, custom properties)
- **UI & Logic**: React.js 18 (loaded via CDN)
- **Data Visualization**: Chart.js 4
- **Animations**: Native CSS Keyframes & HTML5 Canvas

## 🎨 Design System

OmniSight utilizes a custom-built design system tailored for security environments:
- **Color Palette**: Deep space backgrounds (`#07090f`) accented with glowing cyan (`#38bdf8`) and violet (`#a78bfa`).
- **Typography**: `Inter` for highly legible UI elements, and `JetBrains Mono` for logs, IPs, and timestamps.
- **Visual Effects**: Ambient radial gradients, interactive canvas particle network, and backdrop-filter blur (glassmorphism).

## 🛡️ License

OmniSight is proprietary software. All rights reserved.
