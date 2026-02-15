from diffusers import StableDiffusionPipeline
import torch
import config
import os

os.makedirs(config.OUTPUT_DIR, exist_ok=True)

pipe = StableDiffusionPipeline.from_pretrained(
    config.MODEL_ID,
    torch_dtype=torch.float32
)

pipe = pipe.to("cpu")

image = pipe(config.PROMPT).images[0]

image.save(os.path.join(config.OUTPUT_DIR, "generated.png"))

print("\nImage generated and saved in outputs folder.\n")
