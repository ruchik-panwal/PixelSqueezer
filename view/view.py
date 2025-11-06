# view/view.py
import os

class CLIView:
    """Handles Command Line Interface (CLI) interaction."""

    def getPath(self):
        """Prompts the user for the image path."""
        print("\n--- Image Resolution Reducer Tool ---")
        path = input("Enter the full path to the image file: ").strip()
        return path

    def getScaleFactor(self):
        """Prompts the user for the resizing scale factor."""
        while True:
            try:
                # Default to 0.5 (50% reduction in resolution)
                factor_input = input("Enter scale factor (e.g., 0.5 for 50% size): ").strip()
                scale_factor = float(factor_input) if factor_input else 0.5
                if 0.1 <= scale_factor <= 1.0:
                    return scale_factor
                else:
                    self.displayError("Scale factor must be between 0.1 and 1.0.")
            except ValueError:
                self.displayError("Invalid input. Please enter a number.")

    def displayProcessing(self, message):
        """Displays a processing message."""
        print(f"\n[PROCESSING] {message}")

    def displayError(self, error_message):
        """Displays an error message."""
        print(f"\n[ERROR] Operation failed: {error_message}")

    def displaySuccess(self, ratio, output_file):
        """Displays success message and file size reduction ratio."""
        print("\n[SUCCESS] Image successfully resized!")
        print(f"  Output File: {output_file}")
        # Ratio will be > 1.0 if the file size was reduced
        print(f"  File Size Reduction Ratio: {ratio:.2f}:1 (Original Size / New Size)")
        print(f"  Note: The image is now physically smaller (reduced resolution).")

    def displayNoData(self):
        """Displays a message when no data is processed."""
        print("\n[INFO] No data was processed.")