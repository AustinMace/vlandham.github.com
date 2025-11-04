#!/usr/bin/env python3
"""
Simple script to create PWA icons using Python standard library.
Creates PNG files with a gradient background and checkmark icon.
"""
import struct
import zlib

def create_png(width, height, filename):
    """Create a simple PNG file with a gradient background and checkmark."""

    # Create pixel data (RGBA)
    pixels = []
    for y in range(height):
        row = []
        for x in range(width):
            # Create a gradient from purple to blue
            r = int(102 + (118 - 102) * (y / height))
            g = int(126 + (74 - 126) * (y / height))
            b = int(234 + (162 - 234) * (y / height))
            a = 255

            # Draw a simple checkmark in white
            # Checkmark is drawn in the center
            cx, cy = width // 2, height // 2

            # Simple checkmark shape
            is_checkmark = False

            # Short stroke (bottom-left to middle)
            if (x > cx - width//4 and x < cx - width//8 and
                y > cy and y < cy + height//4):
                if abs((y - cy) - (x - (cx - width//4)) * 2) < width//20:
                    is_checkmark = True

            # Long stroke (middle to top-right)
            if (x > cx - width//8 and x < cx + width//4 and
                y > cy - height//4 and y < cy + height//8):
                if abs((y - (cy + height//8)) + (x - (cx - width//8)) * 1.5) < width//20:
                    is_checkmark = True

            if is_checkmark:
                row.extend([255, 255, 255, 255])  # White checkmark
            else:
                row.extend([r, g, b, a])

        pixels.extend([0])  # Filter type
        pixels.extend(row)

    # Create PNG file
    def chunk(chunk_type, data):
        """Create a PNG chunk."""
        chunk_data = chunk_type + data
        crc = zlib.crc32(chunk_data) & 0xffffffff
        return (struct.pack('>I', len(data)) + chunk_data +
                struct.pack('>I', crc))

    # PNG signature
    png_data = b'\x89PNG\r\n\x1a\n'

    # IHDR chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    png_data += chunk(b'IHDR', ihdr_data)

    # IDAT chunk (compressed pixel data)
    idat_data = zlib.compress(bytes(pixels), 9)
    png_data += chunk(b'IDAT', idat_data)

    # IEND chunk
    png_data += chunk(b'IEND', b'')

    # Write to file
    with open(filename, 'wb') as f:
        f.write(png_data)

    print(f'Created {filename}')

# Create icons
create_png(192, 192, '/home/user/vlandham.github.com/todo/icon-192.png')
create_png(512, 512, '/home/user/vlandham.github.com/todo/icon-512.png')

print('Icons created successfully!')
