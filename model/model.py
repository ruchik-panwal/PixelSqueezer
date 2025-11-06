# model/model.py

from PIL import Image
import os
import numpy as np


# -------------------------------------------------------------------
def get_new_dimensions(originalMatrix: np.ndarray, scaleFactor: float) -> tuple:
    origHeight, origWidth = originalMatrix.shape[:2]

    newWidth = int(origWidth * scaleFactor)
    newHeight = int(origHeight * scaleFactor)

    wRatio = origWidth / newWidth
    hRatio = origHeight / newHeight

    return origHeight, origWidth, newHeight, newWidth, hRatio, wRatio


# -------------------------------------------------------------------
def manual_resizing_process(
    originalMatrix: np.ndarray,
    newHeight: int,
    newWidth: int,
    hRatio: float,
    wRatio: float,
) -> np.ndarray:

    origHeight, origWidth, channels = originalMatrix.shape

    # Initialize 3D output matrix (Height x Width x Channels)
    newMatrix = np.zeros((newHeight, newWidth, channels), dtype=np.uint8)

    for r in range(newHeight):
        for c in range(newWidth):
            # Nearest Neighbor Interpolation Logic
            origR = min(int(round(r * hRatio)), origHeight - 1)
            origC = min(int(round(c * wRatio)), origWidth - 1)

            # Copy the entire RGB slice from the original 3D Array
            newMatrix[r, c] = originalMatrix[origR, origC]

    return newMatrix


# -------------------------------------------------------------------
def resize_image_manual(imagePath: str, outputPngPath: str, config: dict) -> dict:
    try:
        # 1. Configuration (Dictionary)
        scaleFactor = config.get("scaleFactor", 0.5)

        # 2. Load and Prepare Data to RGB (3 Channels)
        img = Image.open(imagePath).convert("RGB")
        originalMatrix = np.array(img, dtype=np.uint8)

        # 3. Calculate Dimensions
        origHeight, origWidth, newHeight, newWidth, hRatio, wRatio = get_new_dimensions(
            originalMatrix, scaleFactor
        )

        # 4. Perform Resizing Algorithm
        newMatrix = manual_resizing_process(
            originalMatrix, newHeight, newWidth, hRatio, wRatio
        )

        # 5. Convert New Matrix back to PIL Image and Save in RGB mode
        resizedImg = Image.fromarray(newMatrix, mode="RGB")
        resizedImg.save(outputPngPath, "PNG")

        # 6. Calculate Ratio and Return Results (Dictionary)
        originalSizeBytes = os.path.getsize(imagePath)
        newSizeBytes = os.path.getsize(outputPngPath)
        ratio = originalSizeBytes / newSizeBytes

        resultData = {
            "success": True,
            "originalSizeBytes": originalSizeBytes,
            "newSizeBytes": newSizeBytes,
            "sizeReductionRatio": ratio,
            "error": None,
        }
        return resultData

    except FileNotFoundError:
        return {
            "success": False,
            "error": f"Input file not found at path: {imagePath}",
        }
    except Exception as e:
        return {"success": False, "error": f"Error during manual resizing: {e}"}
