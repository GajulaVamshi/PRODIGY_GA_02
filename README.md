### PRODIGY_GA_02 — README.md

```markdown
# PRODIGY_GA_02 — Image Generation using Stable Diffusion

## 📌 Task-02: Generative AI Internship (Prodigy InfoTech)

Text-to-image generation using a pre-trained Stable Diffusion model.

---

## 🧠 Model & Library

- **Model**: runwayml/stable-diffusion-v1-5
- **Library**: Hugging Face `diffusers`

---

## 📂 Project Structure
PRODIGY_GA_02/
├── src/
│   ├── generate.py
│   └── config.py
├── outputs/
├── requirements.txt
└── README.md
text---

## ⚙️ Generate Image

```bash
python src/generate.py
Change prompt inside the script or via command-line argument (depending on your final version).

🖼️ Output Location
textoutputs/generated.png   (or timestamped / numbered files)

🛠️ Requirements
Bashpip install -r requirements.txt

🎯 Learning Objective
Understand:

latent diffusion models
text conditioning in generative models
practical usage of diffusers library
GPU memory considerations in modern image gen
