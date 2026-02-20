# Incendio Intel - Forest Fire Detection System

An AI-powered early warning system designed to detect and monitor forest fire spread using satellite imagery and Deep Learning with Vision Transformers.

## Features

- Multi-state forest monitoring across Indian states
- Image compression and preprocessing (224x224 for Vision Transformer)
- Patch-based visualization (16x16 patches)
- Fire detection using Vision Transformer architecture
- Real-time prediction results with confidence scores
- Data persistence with Supabase

## Project Structure

```
project/
├── app.py                          # Main Streamlit application
├── pages/                          # Page components
│   ├── home.py                     # Landing page
│   ├── select_state.py             # State selection page
│   ├── upload_image.py             # Image upload page
│   ├── compress_image.py           # Image compression page
│   └── predict.py                  # Prediction and results page
├── utils/                          # Utility modules
│   ├── image_processor.py          # Image processing functions
│   └── model.py                    # ML model prediction logic
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create from .env.example)
└── README.md                      # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root with your Supabase credentials:

```
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
```

### 3. Database Setup

The database schema has already been created with the following tables:

- `states` - List of Indian states for monitoring
- `fire_detections` - Historical fire detection records

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage

1. Click "GET STARTED" on the home page
2. Select a state from the dropdown menu
3. Upload a forest/satellite image
4. Compress the image to 224x224 pixels
5. View the patch visualization (16x16 grid)
6. Click "PREDICT" to analyze the image
7. View the fire detection results with confidence score

## Technology Stack

- **Frontend**: Streamlit
- **Database**: Supabase (PostgreSQL)
- **Image Processing**: Pillow, NumPy
- **ML Architecture**: Vision Transformer (placeholder implementation)

## Model Information

The current implementation uses a simple heuristic-based approach for demonstration. For production use, you should:

1. Train a Vision Transformer model on forest fire datasets
2. Save the trained model weights
3. Replace the `utils/model.py` with actual model inference code
4. Use frameworks like PyTorch or TensorFlow for model loading

## Future Enhancements

- Integration with actual Vision Transformer model
- Real-time satellite data integration
- Weather pattern analysis
- Terrain analysis integration
- Alert notification system
- Historical data visualization
- Multi-image batch processing

## Notes

- The current model is a placeholder for demonstration
- For production, integrate a trained Vision Transformer model
- Ensure proper image quality for accurate predictions
- The system supports common image formats (PNG, JPG, JPEG)
