# PEI Datamasters - Object Detection Project

This project implements YOLOv5-based object detection with a Django web interface for real-time and batch image processing.

## Features

- **Object Detection**: YOLOv5 model for detecting various objects in images
- **Web Interface**: Django-based web application for uploading and processing images
- **Real-time Detection**: Live camera feed processing
- **Batch Processing**: Process multiple images at once
- **Model Training**: Train custom models on your datasets

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up Django Application

```bash
python manage.py migrate
python manage.py runserver
```

### 3. Access the Web Interface

Open your browser and go to `http://localhost:8000`

## Project Structure

```
pei-datamasters/
├── datamasters/          # Django application
│   ├── views.py         # Main application logic
│   ├── models.py        # Database models
│   ├── templates/       # HTML templates
│   └── static/          # CSS, JS, and images
├── pei/                 # Django project settings
├── utils/               # YOLOv5 utility functions
├── models/              # YOLOv5 model architectures
├── data/                # Dataset configurations
├── val.py               # Model validation script
├── detect.py            # Detection script
├── train.py             # Training script
└── export.py            # Model export script
```

## Data Setup

### Option 1: Use Sample Data
The project includes sample configurations in `data/` directory.

### Option 2: Use Google Drive Data
For large datasets, we recommend using Google Drive:

1. Upload your dataset to Google Drive
2. Share the folder and get the link
3. Update the data configuration files to point to your Google Drive data
4. Use Google Drive API or `gdown` to download data when needed

### Dataset Format
Your dataset should follow YOLO format:
```
dataset/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

## Model Files

The project uses YOLOv5 models. You can:
- Use pre-trained models (download automatically)
- Train your own models using `train.py`
- Export models to different formats using `export.py`

## Usage Examples

### Run Detection on Image
```bash
python detect.py --weights yolov5s.pt --source path/to/image.jpg
```

### Validate Model
```bash
python val.py --weights yolov5s.pt --data data/coco128.yaml
```

### Train Custom Model
```bash
python train.py --data data/your-dataset.yaml --weights yolov5s.pt --epochs 100
```

## Web Interface Features

- **Home Page**: Overview and navigation
- **Detection**: Upload images for object detection
- **Real-time Detection**: Live camera feed processing
- **Results**: View detection results with bounding boxes
- **About**: Project information

## Configuration

- Edit `pei/settings.py` for Django settings
- Update `data/` configuration files for your datasets
- Modify `datamasters/views.py` for custom detection logic

## Dependencies

See `requirements.txt` for complete list of dependencies including:
- Django 5.0.2
- PyTorch
- OpenCV
- Ultralytics YOLOv5
- And more...

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is based on YOLOv5 by Ultralytics and follows AGPL-3.0 license.

## Support

For issues and questions:
1. Check the documentation
2. Review existing issues
3. Create a new issue with detailed information
