from PIL import Image
import os

def webp_to_jpg(input_path, output_path=None, quality=95):
    """
    Convert a WebP image to JPG format.
    
    Args:
        input_path: Path to the input .webp file
        output_path: Path for the output .jpg file (optional, defaults to same name)
        quality: JPG quality (1-100, default=95)
    """
    # If no output path specified, use same name with .jpg extension
    if output_path is None:
        output_path = os.path.splitext(input_path)[0] + '.jpg'
    
    # Open the WebP image
    img = Image.open(input_path)
    
    # Convert RGBA to RGB if needed (JPG doesn't support transparency)
    if img.mode in ('RGBA', 'LA', 'P'):
        rgb_img = Image.new('RGB', img.size, (255, 255, 255))
        rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
        img = rgb_img
    
    # Save as JPG
    img.save(output_path, 'JPEG', quality=quality)
    print(f"Converted: {input_path} -> {output_path}")

def batch_convert_webp_to_jpg(folder_path, quality=95):
    """
    Convert all WebP images in a folder to JPG format.
    
    Args:
        folder_path: Path to the folder containing .webp files
        quality: JPG quality (1-100, default=95)
    """
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.webp'):
            input_path = os.path.join(folder_path, filename)
            webp_to_jpg(input_path, quality=quality)

# Example usage:
if __name__ == "__main__":
    # Single file conversion
    webp_to_jpg("image.webp")
    
    # Or specify custom output path
    # webp_to_jpg("input.webp", "output.jpg")
    
    # Batch convert all webp files in current directory
    # batch_convert_webp_to_jpg(".")
