# MediMind AI - Medical Diagnostic Platform

MediMind AI is a comprehensive web-based platform for medical professionals to manage patients and leverage AI for diagnostic assistance.

## Features

- **Secure Doctor Login**: Authenticated access for medical professionals
- **Patient Management**: Add and manage patient records
- **AI-Powered Diagnostics**: Multiple diagnostic tests using AI models
- **Report Generation**: Automatic PDF report generation with results
- **Dashboard Overview**: Quick view of all patients and their statuses
- **Supabase Integration**: Cloud database with PostgreSQL backend

## Supported AI Tests

1. **Chest X-Ray Analysis**: Detects 14 different conditions including:
   - Pneumonia
   - Infiltration
   - Mass
   - Effusion
   - Nodule
   - Atelectasis
   - Cardiomegaly
   - Pleural Thickening
   - Fibrosis
   - Edema
   - Emphysema
   - Hernia
   - Consolidation
   - Pneumothorax

2. **Breast Cancer Histopathology** (Coming soon)
3. **COVID-19 Detection** (Coming soon)

## Getting Started

### Requirements

- Python 3.8+
- Core dependencies: Flask, Flask-SQLAlchemy
- Optional AI features: TensorFlow, NumPy, PIL
- Optional visualization: OpenCV, Matplotlib
- Optional reporting: FPDF

### Installation Options

#### Option 1: Quick Start (Recommended)

Use the provided setup script:

**On Windows:**
```
run_app.bat
```

**On macOS/Linux:**
```
chmod +x run_app.sh
./run_app.sh
```

The script will:
1. Install core dependencies
2. Ask if you want to install AI and visualization dependencies
3. Start the application

#### Option 2: Manual Installation

1. Create a Supabase account and project:
   - Go to [Supabase](https://supabase.com/) and sign up
   - Create a new project
   - Copy your project URL and API key

2. Set up environment variables:
   - Create a `.env` file in the project root with:
   ```
   SUPABASE_URL=your_supabase_url
   SUPABASE_KEY=your_supabase_api_key
   ```

3. Install core dependencies (required):
   ```
   pip install Flask supabase python-dotenv Werkzeug
   ```

4. Install AI dependencies (optional but recommended):
   ```
   pip install tensorflow numpy Pillow
   ```

5. Install visualization and reporting dependencies (optional):
   ```
   pip install opencv-python matplotlib fpdf
   ```

6. Set up Supabase database tables:
   ```
   python setup_supabase.py
   ```

7. Place your AI model files in the `models` directory:
   - Place `pneumonia_model.h5` in the root directory or `models/` folder

### Running the Application

1. Start the Flask server:
   ```
   python app.py
   ```
2. Access the application at `http://localhost:5000`

### Modularity

The application is designed to work even if some dependencies are missing:

- **Core functionality** (patient management, dashboard) will work with just Flask
- **AI features** require TensorFlow and related libraries
- **Visualization** requires OpenCV and Matplotlib
- **Report generation** requires FPDF

## Usage Flow

1. **Login**: Sign in with email (Google authentication in production)
2. **Dashboard**: View all patients or create a new one
3. **New Patient**: Fill out patient details and submit
4. **Test Selection**: Choose from available AI diagnostic tests
5. **Upload Image**: Upload a relevant medical image
6. **View Results**: See AI analysis and add doctor's notes
7. **Generate Report**: Download comprehensive PDF report

## Full Workflow: 14-Disease Chest X-ray Detection

### 1. Setup

- Clone or download the repository.
- Place your AI model files (e.g., `final_chest_disease_model.h5`) in the `models/` directory.
- Install dependencies:
  - Core: `pip install Flask supabase python-dotenv Werkzeug`
  - AI: `pip install tensorflow numpy Pillow`
  - Visualization: `pip install opencv-python matplotlib`
  - Reporting: `pip install fpdf`
- Set up Supabase and environment variables as described above.
- Initialize the database:
  ```
  python setup_supabase.py
  ```

### 2. Running the Application

- Start the Flask server:
  ```
  python app.py
  ```
- Open your browser to:
  `http://localhost:5000`

### 3. Using the 14-Disease Chest X-ray Workflow

1. **Login**: Sign in as a doctor.
2. **Dashboard**: Click "New Patient" to add a patient.
3. **Test Selection**: Choose "Chest X-ray (14 Disease Detection)".
4. **Upload Image**: Upload a chest X-ray image.
5. **AI Analysis**: The system uses the `final_chest_disease_model.h5` model to predict probabilities for all 14 diseases.
6. **Results Page**:
   - Top 3 most likely diseases are highlighted.
   - A table shows all 14 diseases with their probabilities.
   - Diseases above the threshold (e.g., 0.5) are clearly marked.
7. **Doctor Notes**: Add your notes to the result.
8. **Generate Report**: Download a PDF report with all results and notes.

### 4. Customization

- To change the threshold or disease labels, edit `new_chest_disease.py`.
- To add new models, place them in `models/` and update the relevant code in `app.py` and templates.

### 5. Troubleshooting

- If you see "TensorFlow not installed" or "Model not loaded", check your dependencies and model file paths.
- For Supabase/database issues, verify your `.env` settings and Supabase project configuration.

## Adding Your Own Models

To add more AI models:
1. Place your trained model (.h5 format) in the `models/` directory
2. Update the corresponding image processing functions in `app.py`
3. Add the new test option to the test selection page
