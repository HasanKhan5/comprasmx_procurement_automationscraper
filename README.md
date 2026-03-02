📄 ComprasMX Tender Scraper & Automation System
🚀 Project Overview

• The ComprasMX Tender Scraper is an advanced Python-based automation system designed to extract, process, validate, and store public procurement tender data from the Mexican government procurement portal:
https://comprasmx.buengobierno.gob.mx

• The project uses browser automation + network interception to capture structured tender data directly from backend API responses, ensuring high accuracy and efficiency compared to traditional HTML scraping.

• This system automates the complete tender data pipeline — from discovery to database storage — making it suitable for large-scale procurement intelligence and tender monitoring workflows.

🎯 Objectives
Automatically collect tender procedure listings from the ComprasMX portal
Capture API responses using network traffic interception
Extract detailed tender information from dynamic pages
Detect and prevent duplicate records
Validate tender deadlines
Store structured data into a database
Generate HTML tender documents for archival purposes

⚙️ Tech Stack
Python
Selenium WebDriver
Selenium Wire (API request interception)
MySQL (PyMySQL)
Regex & HTML Parsing
JSON Processing
Automation & Data Pipeline Logic


🧠 Key Features
✅ API-Based Data Extraction
✅ Intelligent Pagination Handling
✅ Dynamic Tender Detail Scraping
✅ Data Cleaning & Normalization
✅ Duplicate Detection System
✅ Automated Document Archiving
✅ Database Integration


🔄 Workflow Architecture
Website Load
      ↓
API Request Interception (Selenium Wire)
      ↓
JSON Tender Extraction
      ↓
Detail Page Automation
      ↓
Data Cleaning & Validation
      ↓
Duplicate Check
      ↓
Deadline Verification
      ↓
HTML Document Generation
      ↓
Database Insertion


📂 Project Structure
project/
│
├── collect_link_api.py        # Entry point & pagination logic
├── scrap.py               # Tender detail extraction
├── insert_on_database.py  # DB operations & file creation
├── database.py            # Database connection handler
├── Global_var.py          # Global configuration variables


🏆 Highlights
Hybrid scraping approach (API + Browser Automation)
Production-style retry and error recovery logic
Data validation before persistence
Scalable architecture for large tender datasets
