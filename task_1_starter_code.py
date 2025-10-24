import os
import argparse
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

INPUT_DIR = "input_images"
OUTPUT_PDF = "output.pdf"
PAGE_SIZE = A4  # width, height in points (1 pt = 1/72 inch) 

def preprocess_image(image_path: str):
    """This function should do all preprocessing of the images 

    Args:
        image_path (str): The Input path of the image

    Returns:
        _type_: The preprocessed image
    """
    # Remove transparent background and crop to visible area or any other preprocessing steps

    try:
        img = Image.open(image_path).convert("RGBA")
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
        # Remove transparency
        background = Image.new("RGB", img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        return background
    except Exception as e:
        print(f"⚠️ Skipping {image_path}: {e}")
        return None
def compress_image(img: Image.Image, output_path: str, quality: int = 80):
    """
    Compress a Pillow image and save it to disk.
    """
    img.convert("RGB").save(output_path, "JPEG", quality=quality, optimize=True)
    return output_path


class Page:
    """Represents a single PDF page for rectangle packing."""

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.free_rects = [(0, 0, width, height)]  # list of free rectangles
        self.placed_images = []  # (x, y, img_width, img_height, img_path)

    def place_image(self, img_width: int, img_height: int, img_path: str):
        """
        Try to place an image in one of the free rectangles using Guillotine algorithm.

        Args:
            img_width (int): Width in points
            img_height (int): Height in points
            img_path (str): Path of image to place

        Returns:
            (x, y) if placed, else None
        """
        for i, (x, y, w, h) in enumerate(self.free_rects):
            if img_width <= w and img_height <= h:
                self.placed_images.append((x, y, img_width, img_height, img_path))
                # Split free rectangle
                self.free_rects.pop(i)
                self.free_rects.append((x + img_width, y, w - img_width, img_height))
                self.free_rects.append((x, y + img_height, w, h - img_height))
                return x, y
        return None
    
def generate_pdf(input_dir: str, output_pdf_path: str, page_size_name: str, compression: int = 80):
    """
    Generate a PDF with optimally packed images.

    Args:
        input_dir (str): Folder containing images
        output_pdf_path (str): Output PDF path
        page_size_name (str): "A4" or "LETTER"
        compression (int): JPEG compression quality
    """
    # Validate input folder
    if not os.path.exists(input_dir):
        raise FileNotFoundError(f"Input folder '{input_dir}' does not exist.")
    image_files = [os.path.join(input_dir, f) for f in os.listdir(input_dir) if f.lower().endswith(".png")]
    if not image_files:
        raise FileNotFoundError(f"No PNG images found in '{input_dir}'.")

    # Choose page size
    page_size = A4 if page_size_name.upper() == "A4" else LETTER
    page_width, page_height = page_size

    # Preprocess and compress images
    processed_images = []
    for img_path in image_files:
        img = preprocess_image(img_path)
        if img:
            tmp_path = img_path.replace(".png", "_compressed.jpg")
            compress_image(img, tmp_path, compression)
            processed_images.append(tmp_path)

    # Sort images by area (largest first)
    processed_images.sort(key=lambda p: Image.open(p).size[0] * Image.open(p).size[1], reverse=True)

    # Start placing images
    pages = [Page(page_width, page_height)]
    for img_path in processed_images:
        img = Image.open(img_path)
        img_w_pt, img_h_pt = img.size[0] * 0.75, img.size[1] * 0.75  # px → pt

        placed = False
        for page in pages:
            if page.place_image(img_w_pt, img_h_pt, img_path):
                placed = True
                break
        if not placed:
            # New page
            new_page = Page(page_width, page_height)
            new_page.place_image(img_w_pt, img_h_pt, img_path)
            pages.append(new_page)

    # Generate PDF
    c = canvas.Canvas(output_pdf_path, pagesize=page_size)
    for page in pages:
        for x, y, w, h, img_path in page.placed_images:
            c.drawImage(img_path, x, page_height - y - h, width=w, height=h)
        c.showPage()
    c.save()
    print(f"✅ PDF saved as '{output_pdf_path}' with {len(pages)} pages.")


# -------------------------------
# CLI
# -------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pack images into a PDF efficiently.")
    parser.add_argument("--input_dir", default="input_images", help="Directory of input PNG images")
    parser.add_argument("--output_pdf", default="output.pdf", help="Output PDF file path")
    parser.add_argument("--page_size", default="A4", choices=["A4", "LETTER"], help="Page size")
    parser.add_argument("--compression", type=int, default=80, help="JPEG compression quality (1-95)")
    args = parser.parse_args()

    generate_pdf(args.input_dir, args.output_pdf, args.page_size, args.compression)




# def compress_images(input_image_path: str, output_image_path: str, compression_level: int=5):
#     """This function should compress the images to make the PDF size as minimun 

#     Args:
#         input_image_path (str): The path of the input image
#         output_image_path (str): The path to save the compressed image
#         compression_level (int) default 5: The compression level Ex: 0-9 where 0 is no compression and 9 is maximum compression

#     Returns:
#         _type_: The path of the compressed image
#     """
#     # Write the logic to compress the images here
#     img = Image.open(input_image_path)
#     img.save(output_image_path, "JPEG",  quality=85, optimize=True)  # adjust quality for compression
#     return output_image_path



# if __name__ == "__main__":
    
#     generate_pdf(INPUT_DIR, OUTPUT_PDF, PAGE_SIZE)