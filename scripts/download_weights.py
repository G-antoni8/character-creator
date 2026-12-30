"""Downloads the AI model into the Hunyuan folder.
Usage: <HY3D>\\python_standalone\\python.exe -s download_weights.py <HY3D folder>"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else os.environ["HY3D_ROOT"]
os.environ["HF_HUB_CACHE"] = os.path.join(root, "HuggingFaceHub")
from huggingface_hub import snapshot_download
folder = snapshot_download("tencent/Hunyuan3D-2mini",
                           allow_patterns=["hunyuan3d-dit-v2-mini-turbo/*", "hunyuan3d-vae-v2-mini-turbo/*", "*.md"])
print("OK", folder)
