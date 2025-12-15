import sys
import torch
import torchvision.transforms as transforms
from PIL import Image

def predict(image_path):
    try:
        model = torch.jit.load("model.pt")
        model.eval()
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    try:
        input_image = Image.open(image_path).convert("RGB")
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    preprocess = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    input_tensor = preprocess(input_image)
    input_batch = input_tensor.unsqueeze(0)

    with torch.no_grad():
        output = model(input_batch)

    probabilities = torch.nn.functional.softmax(output[0], dim=0)
    top3_prob, top3_catid = torch.topk(probabilities, 3)

    print("\n--- Top 3 Predictions ---")
    for i in range(top3_prob.size(0)):
        print(f"Class ID: {top3_catid[i].item()} | Probability: {top3_prob[i].item():.4f}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python inference.py <path_to_image>")
    else:
        predict(sys.argv[1])