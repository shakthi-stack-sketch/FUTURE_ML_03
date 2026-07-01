# HirePilot: AI-Powered Resume Screening & Candidate Ranking System

HirePilot is a production-quality recruitment platform designed to automate the screening process by ranking resumes against job descriptions using advanced NLP and weighted scoring.

## 🚀 Key Features

- **Multi-Format Parsing**: Support for PDF, DOCX, and TXT resumes.
- **Intelligent Ranking**: Weighted scoring based on Skills (60%), Experience (20%), and Education (20%), combined with TF-IDF Cosine Similarity (30%).
- **Skill Gap Analysis**: Automatically identifies matched and missing skills.
- **ATS Compliance Checker**: Heuristic-based score to determine how well the resume is optimized for Applicant Tracking Systems.
- **Analytics Dashboard**: KPI cards and interactive Plotly charts for candidate distribution and rankings.
- **AI Summary**: Automatically generates recruiter-friendly summaries for every candidate.
- **Professional Exports**: Download results as CSV or high-quality PDF reports.

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **NLP**: NLTK, Regex
- **Analytics**: Pandas, NumPy, Plotly
- **Machine Learning**: Scikit-learn (TF-IDF, Cosine Similarity)
- **Document Processing**: pdfplumber, python-docx
- **Reporting**: ReportLab

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd rs.futureinterns
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```

## 📂 Project Structure

- `app.py`: Main Streamlit entry point.
- `utils/`: Logic modules (Parser, NLP Engine, Ranking, Dashboard, Exporter).
- `styles.py`: Custom CSS for premium UI.
- `templates.py`: JD templates for quick testing.
- `requirements.txt`: List of dependencies.
- `README.md`: Documentation.

## 📝 License

This project is part of the HirePilot AI Development program.
