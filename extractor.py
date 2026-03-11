from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image
import torch

# Load model
processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-printed")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-printed")

# Load image
image = Image.open(r"C:\Users\satmak421\Downloads\screenshot (2).png").convert("RGB")

# Preprocess
pixel_values = processor(images=image, return_tensors="pt").pixel_values

# Generate text
generated_ids = model.generate(pixel_values)

# Decode
generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("===== OCR OUTPUT =====")
print(generated_text)