# generate_image.py

import torch
from diffusers import StableDiffusionPipeline
import uuid

# Load model only once
pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4", torch_dtype=torch.float32)
pipe = pipe.to("cpu")

def generate_image(prompt):
    image = pipe(prompt).images[0]
    filename = f"generated/{uuid.uuid4().hex[:8]}.png"
    image.save(filename)
    return image
