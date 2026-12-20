
import torch
from torchvision import models, transforms
from PIL import Image
import os

weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)
model.eval()

categories = weights.meta["categories"]

transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

print("====================================")
print("       IMAGE CLASSIFICATION")
print("====================================")

for file in os.listdir(folder_path):

    if file.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(folder_path, file)

        try:
            image = Image.open(image_path).convert("RGB")
            image_tensor = transform(image).unsqueeze(0)

            with torch.no_grad():
                output = model(image_tensor)

            probabilities = torch.nn.functional.softmax(output[0], dim=0)

            confidence, predicted = torch.max(probabilities, 0)

            label = categories[predicted.item()]

            print("\nImage:", file)
            print("Predicted Label:", label)
            print("Confidence:", round(confidence.item() * 100, 2), "%")

        except Exception as e:
            print("Error processing", file, ":", e)

print("\nImage classification completed!")
