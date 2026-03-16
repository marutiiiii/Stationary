# Inventory System

A Flask-based inventory management system with Streamlit testing interface.

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Backend Setup
1. Configure your Supabase database with the required tables:
   - `standards` (id, standard)
   - `books` (id, book_name, publisher)
   - `book_sets` (id, standard_id, book_id, qty, rate)
   - `students` (id, student_name, roll_no, standard_id)

2. Update `backend/database.py` with your Supabase credentials

### 3. Run the Backend
```bash
cd backend
python app.py
```
The backend will run on `http://localhost:5000`

### 4. Run the Frontend (Testing UI)
```bash
streamlit run frontend.py
```
The testing UI will open in your browser

## Excel File Formats

### Books Upload
- Each sheet represents a standard
- Required columns: `Book Name`, `Publisher`, `Qty`, `Rate`

### Students Upload
- Single sheet
- Required columns: `Name`, `Roll`, `Std`

## API Endpoints

- `POST /upload-books` - Upload books Excel file
- `POST /upload-students` - Upload students Excel file
- `GET /student-books/<standard_id>` - Get books for a standard
- `GET /student-total/<standard_id>` - Calculate total price for a standard

## Testing

Use the Streamlit UI to test all functionality:
1. Upload books and students Excel files
2. View books by standard
3. Calculate total prices
4. Monitor backend status
