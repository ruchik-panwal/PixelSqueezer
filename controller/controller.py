# controller/controller.py

import os
from view.view import CLIView
# CORRECTED: Import the manual resizing function by its actual name
from model.model import resize_image_manual 


class Controller:
    def __init__(self):
        # Instantiate the View
        self.view = CLIView()

    def run_resizer(self):
        """Orchestrates the user interaction and resizing process."""

        # 1. Get Input from the View
        image_path = self.view.getPath()

        if not image_path:
            self.view.displayError("Path cannot be empty.")
            return

        scale_factor = self.view.getScaleFactor()
        
        # --- PREPARE THE CONFIG DICTIONARY (MATCHES MODEL INPUT) ---
        # The Model expects a dictionary with the key 'scaleFactor' (camel case)
        config_data = {
            "scaleFactor": scale_factor,
        }

        # 2. Determine output file path
        try:
            filename = os.path.basename(image_path)
            base_name = filename.rsplit(".", 1)[0]
            # Output file name includes the scale factor for clarity
            output_file = os.path.join(
                os.getcwd(), f"{base_name}_resized_{int(scale_factor*100)}p.png"
            )
        except:
            output_file = "resized_image.png"  # Fallback

        # 3. Call the Model (Resizing logic)
        self.view.displayProcessing(f"Resizing to {scale_factor*100}% resolution...")

        # FIX APPLIED HERE: Pass the config dictionary instead of scale_factor
        # The Model now returns a dictionary (result_data), not a tuple.
        result_data = resize_image_manual(
            image_path, 
            output_file, 
            config=config_data # <--- Corrected argument passing
        )

        # 4. Handle Output based on Model's structured Dictionary result
        # Extract necessary values from the dictionary
        error_message = result_data.get('error')
        ratio = result_data.get('sizeReductionRatio', 0)
        success = result_data.get('success', False)
        
        if not success or error_message:
            self.view.displayError(error_message or "An unknown error occurred during processing.")
        elif ratio > 0:
            self.view.displaySuccess(ratio, output_file)
        else:
            self.view.displayNoData()