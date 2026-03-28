# Data Configuration

This directory contains dataset configuration files for YOLOv5 training and inference.

## Configuration Files

- `coco128.yaml` - Sample COCO dataset configuration (128 images)
- `hyp.*.yaml` - Hyperparameter configurations for training
- Custom dataset configurations can be added here

## Google Drive Integration

For large datasets, we recommend using Google Drive:

### Setup Instructions

1. **Upload your dataset to Google Drive**
   - Create a folder structure like:
     ```
     MyDrive/
     └── PEI-Dataset/
         ├── images/
         │   ├── train/
         │   └── val/
         └── labels/
             ├── train/
             └── val/
     ```

2. **Share the folder**
   - Right-click on the folder → Share → Get link
   - Make sure the link is publicly accessible

3. **Update your dataset YAML**
   ```yaml
   path: ../datasets/your-dataset  # or use Google Drive path
   train: images/train
   val: images/val
   
   # Classes (modify according to your dataset)
   names:
     0: your_class_0
     1: your_class_1
     # ... more classes
   ```

### Using Google Drive Data

Option 1: **Mount Google Drive (Colab)**
```python
from google.colab import drive
drive.mount('/content/drive')
```

Option 2: **Download using gdown**
```bash
pip install gdown
gdown https://drive.google.com/uc?id=YOUR_FILE_ID
```

Option 3: **Use Google Drive API**
```python
from googleapiclient.discovery import build
# Use Google Drive API to download files
```

## Dataset Format

Your dataset should follow this structure:
```
dataset/
├── images/
│   ├── train/
│   │   ├── image1.jpg
│   │   └── image2.jpg
│   └── val/
│       ├── image3.jpg
│       └── image4.jpg
└── labels/
    ├── train/
    │   ├── image1.txt
    │   └── image2.txt
    └── val/
        ├── image3.txt
        └── image4.txt
```

### Label Format
Each `.txt` file should contain:
```
<class_id> <x_center> <y_center> <width> <height>
```

All values should be normalized (0-1).

## Example Custom Dataset Configuration

Create a new YAML file for your dataset:

```yaml
# Custom dataset configuration
path: ../datasets/my-custom-dataset
train: images/train
val: images/val
test: images/test  # optional

# Number of classes
nc: 3

# Class names
names:
  0: person
  1: car
  2: bicycle
```
