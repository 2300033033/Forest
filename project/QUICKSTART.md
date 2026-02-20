# Quick Start Guide - Incendio Intel

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Supabase account (database is already configured)

## Installation Steps

### 1. Install Required Packages

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Your `.env` file should already be configured with:
```
SUPABASE_URL=<your_supabase_url>
SUPABASE_ANON_KEY=<your_supabase_anon_key>
```

### 3. Run the Application

```bash
streamlit run app.py
```

## Using the Application

### Step 1: Home Page
- Open the app in your browser (typically http://localhost:8501)
- Click "GET STARTED"

### Step 2: Select State
- Choose a state from the dropdown (8 Indian states available)
- Click "NEXT"

### Step 3: Upload Image
- Click "Choose a forest image" or drag and drop
- Supported formats: PNG, JPG, JPEG
- Click "COMPRESS INTO 224*224"

### Step 4: View Compression
- See the compressed 224x224 image
- View the 16x16 patch visualization
- Click "NEXT"

### Step 5: Predict
- Review the processed image
- Click "PREDICT" to analyze
- View results (FIRE or NO FIRE) with confidence score

### Step 6: New Prediction
- Click "NEW PREDICTION" to start over

## Sample Test Images

For testing, you can use:
- Forest fire images from Google Images
- Satellite imagery of forests
- Aerial photographs of forest areas

## Troubleshooting

### Import Errors
```bash
pip install --upgrade -r requirements.txt
```

### Database Connection Issues
- Verify your `.env` file has correct Supabase credentials
- Check that SUPABASE_URL and SUPABASE_ANON_KEY are set

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

## Database Schema

The application uses two tables:

1. **states** - List of monitored states
2. **fire_detections** - Historical predictions with timestamps

All data is automatically saved to Supabase.

## Next Steps

To integrate a real Vision Transformer model:

1. Train your model on forest fire datasets
2. Save model weights (e.g., model.pth or model.h5)
3. Update `utils/model.py` with actual inference code
4. Install additional ML libraries (torch, transformers, etc.)

## Support

For issues or questions, check:
- README.md for detailed documentation
- Streamlit docs: https://docs.streamlit.io
- Supabase docs: https://supabase.com/docs
