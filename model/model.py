# model/model.py

from PIL import Image
import os
import numpy as np

def resize_image_manual(imagePath, outputPngPath, config: dict):

    try:
        # Configuration retrieved from the Dictionary
        scaleFactor = config.get("scaleFactor", 0.5)

        # Step 1: Load and Prepare Data
        img = Image.open(imagePath).convert("L")
        originalMatrix = np.array(img, dtype=np.uint8)

        origHeight, origWidth = originalMatrix.shape
        newWidth = int(origWidth * scaleFactor)
        newHeight = int(origHeight * scaleFactor)

        # Calculate the step sizes for sampling
        wRatio = origWidth / newWidth
        hRatio = origHeight / newHeight

        # Step 2: Create New 2D Array and Manually Resize
        newMatrix = np.zeros((newHeight, newWidth), dtype=np.uint8)

        for r in range(newHeight):
            for c in range(newWidth):

                # Nearest Neighbor Interpolation Logic
                origR = min(int(round(r * hRatio)), origHeight - 1)
                origC = min(int(round(c * wRatio)), origWidth - 1)

                newMatrix[r, c] = originalMatrix[origR, origC]

        # Step 3: Convert New Matrix back to PIL Image and Save
        resizedImg = Image.fromarray(newMatrix, mode="L")
        resizedImg.save(outputPngPath, "PNG")

        # Step 4: Calculate Ratio and Return a Structured Dictionary
        originalSizeBytes = os.path.getsize(imagePath)
        newSizeBytes = os.path.getsize(outputPngPath)

        ratio = originalSizeBytes / newSizeBytes

        # Dictionary for Results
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