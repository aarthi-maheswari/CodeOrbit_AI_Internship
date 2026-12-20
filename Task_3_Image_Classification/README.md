# Image Classification Using a Pretrained Model

This is my third project for the CodeOrbit Tech Artificial Intelligence Internship. I created an image classification program using Python and a pretrained ResNet18 model.

The program takes images from a folder and predicts the objects present in them.

## Features

- Uses a pretrained ResNet18 model.
- Classifies JPG and PNG images.
- Displays the predicted image label.
- Displays prediction confidence.
- Processes multiple images from a folder.

## Technologies Used

- Python
- PyTorch
- Torchvision
- Pillow
- Visual Studio Code

## Model Explanation

ResNet18 is a pretrained deep learning model used for image classification. It has already been trained on the ImageNet dataset. I used this model to identify objects in sample images without training a model from scratch.

## How to Run

1. Install the required libraries:

```bash
python -m pip install torch torchvision pillow --index-url https://download.pytorch.org/whl/cpu
```

2. Keep the images inside the `images` folder.
3. Open the terminal in the project folder.
4. Run:

```bash
python image_classification.py
```

## Project Name

Image Classification Using a Pretrained Model

## Internship

CodeOrbit Tech – Artificial Intelligence Internship