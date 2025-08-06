# 🏛️ Court-Data Fetcher & Mini Dashboard

A lightweight web app to fetch and display Delhi High Court case metadata by case type, number, and year.

## ⚙️ Tech Stack
- Python + Flask (Backend)
- Playwright (Browser automation)
- HTML + Bootstrap (Frontend)

---

## 🎯 Court Targeted
**Delhi High Court**  
URL: https://delhihighcourt.nic.in/app/get-case-type-status

---

## 📸 Features
- Form input for Case Type, Number, and Filing Year
- Automatically extracts numeric CAPTCHA (from HTML span)
- Submits form using real browser session via Playwright
- Displays:
  - Case number and status
  - Petitioner vs Respondent
  - Listing Date / Court Number

---

## 🔐 CAPTCHA Strategy
Delhi HC uses numeric CAPTCHA rendered as plain text inside a `<span id="captcha-code">`.  
No image, no OCR required. We extract it directly via DOM.

---

## 🚀 Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/yourusername/court-data-fetcher.git
   cd court-data-fetcher
