from PIL import Image, ImageDraw
import os

# Create icons folder if it doesn't exist
os.makedirs('icons', exist_ok=True)

# Icon sizes needed
sizes = [72, 96, 128, 144, 152, 192, 384, 512]

for size in sizes:
    # Create a new image with black background
    img = Image.new('RGB', (size, size), color='#121212')
    draw = ImageDraw.Draw(img)
    
    # Draw an orange circle (bell representation)
    circle_size = size * 0.6
    left = (size - circle_size) / 2
    top = (size - circle_size) / 2
    right = left + circle_size
    bottom = top + circle_size
    
    draw.ellipse([left, top, right, bottom], fill='#ff6600')
    
    # Save the image
    img.save(f'icons/icon-{size}x{size}.png')
    print(f'Created icon-{size}x{size}.png')
