#!/usr/bin/env python3
"""
Test script to verify DewarpNet setup and dependencies
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import torch
        print(f"✓ PyTorch {torch.__version__}")
    except ImportError as e:
        print(f"✗ PyTorch: {e}")
        return False
        
    try:
        import torchvision
        print(f"✓ TorchVision {torchvision.__version__}")
    except ImportError as e:
        print(f"✗ TorchVision: {e}")
        return False
        
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__}")
    except ImportError as e:
        print(f"✗ OpenCV: {e}")
        return False
        
    try:
        import numpy as np
        print(f"✓ NumPy {np.__version__}")
    except ImportError as e:
        print(f"✗ NumPy: {e}")
        return False
        
    try:
        import matplotlib
        print(f"✓ Matplotlib {matplotlib.__version__}")
    except ImportError as e:
        print(f"✗ Matplotlib: {e}")
        return False
        
    try:
        from models import get_model
        print("✓ DewarpNet models module")
    except ImportError as e:
        print(f"✗ DewarpNet models: {e}")
        return False
        
    try:
        import pytorch_ssim
        print("✓ PyTorch SSIM module")
    except ImportError as e:
        print(f"✗ PyTorch SSIM: {e}")
        return False
        
    return True

def check_models():
    """Check if required model files exist"""
    print("\nChecking model files...")
    
    models_dir = "./eval/models/"
    required_models = [
        "unetnc_doc3d.pkl",
        "dnetccnl_doc3d.pkl"
    ]
    
    all_exist = True
    for model in required_models:
        model_path = os.path.join(models_dir, model)
        if os.path.exists(model_path):
            print(f"✓ {model}")
        else:
            print(f"✗ {model} (missing)")
            all_exist = False
            
    return all_exist

def check_input_image():
    """Check if input image exists"""
    print("\nChecking input image...")
    
    image_path = "./image/book-page.jpg"
    if os.path.exists(image_path):
        print(f"✓ {image_path}")
        return True
    else:
        print(f"✗ {image_path} (missing)")
        return False

def main():
    print("DewarpNet Setup Test")
    print("=" * 50)
    
    imports_ok = test_imports()
    models_ok = check_models()
    image_ok = check_input_image()
    
    print("\n" + "=" * 50)
    if imports_ok and models_ok and image_ok:
        print("✓ All checks passed! Ready to run DewarpNet.")
    else:
        print("✗ Some requirements are missing:")
        if not imports_ok:
            print("  - Install missing Python packages")
        if not models_ok:
            print("  - Download pre-trained models from:")
            print("    https://drive.google.com/drive/folders/1yFiYBIkrY61IuRniiV4MLF3jyrNeVd2I?usp=sharing")
            print("    Extract to ./eval/models/")
        if not image_ok:
            print("  - Input image not found")

if __name__ == "__main__":
    main()
