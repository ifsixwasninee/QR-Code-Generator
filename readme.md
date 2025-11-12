# Custom QR Code Generator

A lightweight Python application for generating customized QR codes with configurable colors and parameters.

## Overview

This project provides a simple yet effective tool to generate QR codes from text or URLs. The generated QR codes feature custom styling with a distinctive green fill color (#6aff9b) and can be saved as PNG images.

## Features

- Generate QR codes from any text or URL
- Customizable fill color (default: #6aff9b)
- Configurable error correction level
- Adjustable box size and border width
- Simple command-line interface
- PNG output format

## Requirements

- Python 3.6 or higher
- qrcode library
- Pillow (PIL) library

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Custom QR Code Generator"
```

2. Install required dependencies:
```bash
pip install qrcode[pil]
```

## Usage

1. Open `Qr_code.py` and modify the text variable with your desired content:
```python
text = "https://your-url.com"
```

2. Optionally, change the output file name:
```python
file_name = "qr_code.png"
```

3. Run the script:
```bash
python Qr_code.py
```

4. The QR code will be saved as a PNG image in the same directory.

## Configuration

The QR code generator can be customized with the following parameters in the `generate_qr_code()` function:

- **version**: Controls the size of the QR code (1 is the smallest, 40 is the largest)
- **error_correction**: Error correction level (ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H)
- **box_size**: Size of each box in pixels
- **border**: Thickness of the border (minimum is 4)
- **fill_color**: Foreground color of the QR code
- **back_color**: Background color of the QR code

## Example

```python
from Qr_code import generate_qr_code

# Generate a QR code for a website
generate_qr_code("https://example.com", "my_qrcode.png")
```

## Project Structure

```
Custom QR Code Generator/
│
├── Qr_code.py          # Main QR code generation script
├── readme.md           # Project documentation
├── testing.md          # Testing procedures and test cases
└── qr_code.png         # Generated QR code output (created after running)
```

## Error Correction Levels

- **ERROR_CORRECT_L**: Recovers up to 7% of data
- **ERROR_CORRECT_M**: Recovers up to 15% of data
- **ERROR_CORRECT_Q**: Recovers up to 25% of data
- **ERROR_CORRECT_H**: Recovers up to 30% of data

## Troubleshooting

**Issue**: ModuleNotFoundError: No module named 'qrcode'
**Solution**: Install the qrcode library using `pip install qrcode[pil]`

**Issue**: QR code doesn't scan properly
**Solution**: Increase the error correction level or ensure sufficient border size

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Created as part of a Python learning project.

## Acknowledgments

- qrcode library by Lincoln Loop
- Python Imaging Library (Pillow) by the Pillow team


