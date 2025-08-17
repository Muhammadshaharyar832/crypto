# Crypto Ambassador Console

## Overview

This is a full professional Streamlit application for cryptocurrency brand ambassadors. It includes:

- Clients management (add, update, delete, view)
- Multi-level referrals & commission tracking (L1 & L2)
- Office & Zoom consultations management
- Marketing orders tracking (flyers, posters, mugs)
- Reports & CSV export
- Settings for paths and default country/language
- Safe execution of Python scripts (e.g., budget mapping tool)

## Setup Instructions

1. **Clone or download the project folder**
2. **Install required packages**

```bash
pip install -r requirements.txt
```

3. **Run the Streamlit app**

```bash
streamlit run app.py
```

4. **Open the local URL** displayed in the terminal (usually [http://localhost:8501](http://localhost:8501))

## Project Structure

```
CryptoAmbassador/
│
├── app.py                  # Main Streamlit application
├── ambassador_full.db      # SQLite database file (auto-created)
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── budget_mapping_tool.py  # Optional Python script integration
```

## Features

### Clients Management

- Add new clients with name, email, language, status, and notes
- View all clients in a table
- Update or delete client records (optional future enhancement)

### Referrals

- Add new referrals linked to clients
- Track commission for each referral (8% L1, optional L2)
- View referral table
- Export referrals to CSV

### Consultations

- Track office and Zoom consultations
- Include Zoom link, duration, and notes

### Marketing Orders

- Track orders for flyers, posters, and mugs
- Include quantity, cost, vendor, and status
- View marketing orders table
- Export marketing orders to CSV

### Reports

- Export clients, referrals, and marketing orders to CSV
- Generate summary reports for management

### Settings

- Configure Python executable and script paths
- Set default country and language
- Run external Python scripts safely via Streamlit interface

## Notes

- Database (`ambassador_full.db`) is auto-created on first run
- All paths for scripts and budget files should be valid Windows paths
- Multi-language support includes English, Urdu, and Hindi
- This project is ready for deployment and client demonstration

