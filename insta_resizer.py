import os
from PIL import Image

def upload_image():
    # Get info
    raw_path = input("Drag and drop the original image here (or type path): ").strip(" &\"'")

    
    # Find next file name
    desc_dir = 'instagram'
    existing_nums = [
        int(f.split('.')[0]) for f in os.listdir(desc_dir) 
        if f.split('.')[0].isdigit()
    ]
    next_num = f"{max(existing_nums) + 1:02d}" if existing_nums else "01"
    filename = f"{next_num}.jpg"

    # Get directory of images
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_dir = os.path.join(script_dir, 'instagram')

    os.makedirs(full_dir, exist_ok=True)
    
    try:
        with Image.open(raw_path) as img:
            img = img.convert('RGB')

            # Save full image
            img_full = img.copy()
            img_full.thumbnail((1080, 1080), Image.Resampling.LANCZOS)
            img_full.save(os.path.join(full_dir, filename), "JPEG", quality=85)
            
            print(f"\nImage saved as {filename}")

    except Exception as e:
        print(f"Error processing image: {e}")

if __name__ == "__main__":
    upload_image()