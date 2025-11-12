# Testing Documentation

## Overview

This document outlines the testing procedures and test cases for the Custom QR Code Generator project.

## Testing Environment

- **Python Version**: 3.6+
- **Required Libraries**: qrcode, Pillow
- **Operating Systems Tested**: Windows, macOS, Linux

## Test Setup

Before running tests, ensure all dependencies are installed:

```bash
pip install qrcode[pil]
pip install pytest  # Optional, for automated testing
```

## Manual Testing Procedures

### Test Case 1: Basic QR Code Generation

**Objective**: Verify that a QR code can be generated from a simple text string.

**Steps**:
1. Set `text = "Hello World"`
2. Set `file_name = "test_basic.png"`
3. Run `python Qr_code.py`
4. Verify that `test_basic.png` is created

**Expected Result**: 
- QR code image file is created
- Console displays: "QR Code successfully saved & generated as test_basic.png"
- QR code can be scanned and returns "Hello World"

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 2: URL QR Code Generation

**Objective**: Verify that a QR code can be generated from a URL.

**Steps**:
1. Set `text = "https://github.com"`
2. Set `file_name = "test_url.png"`
3. Run the script
4. Scan the generated QR code with a mobile device

**Expected Result**: 
- QR code is generated successfully
- Scanning redirects to https://github.com
- Image has custom green fill color

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 3: Special Characters

**Objective**: Test QR code generation with special characters.

**Steps**:
1. Set `text = "Test@#$%^&*()_+-={}[]|:;<>?,./"`
2. Generate QR code
3. Scan and verify content

**Expected Result**: 
- QR code generates without errors
- All special characters are preserved when scanned

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 4: Long Text Input

**Objective**: Test with extended text content.

**Steps**:
1. Set `text` to a paragraph of 500+ characters
2. Generate QR code
3. Scan and verify readability

**Expected Result**: 
- QR code generates (may be more complex/larger)
- All content is scannable and accurate

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 5: Empty String

**Objective**: Test error handling for empty input.

**Steps**:
1. Set `text = ""`
2. Run the script
3. Observe behavior

**Expected Result**: 
- Script should handle gracefully or generate minimal QR code

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 6: Custom Color Verification

**Objective**: Verify custom color is applied correctly.

**Steps**:
1. Generate a QR code with default settings
2. Open the image in an image viewer
3. Check that the fill color is #6aff9b (light green)

**Expected Result**: 
- QR code displays with green foreground color
- Background is white

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 7: Different Error Correction Levels

**Objective**: Test all error correction levels.

**Steps**:
1. Test with `ERROR_CORRECT_L`
2. Test with `ERROR_CORRECT_M`
3. Test with `ERROR_CORRECT_Q`
4. Test with `ERROR_CORRECT_H`
5. Compare file sizes and scanning reliability

**Expected Result**: 
- All levels generate valid QR codes
- Higher levels create more complex patterns
- All codes scan correctly

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 8: File Overwrite

**Objective**: Verify behavior when output file already exists.

**Steps**:
1. Generate a QR code with `file_name = "test.png"`
2. Run the script again with same filename
3. Check if file is overwritten

**Expected Result**: 
- File is overwritten successfully
- No errors occur
- New content matches second generation

**Status**: ✅ Pass / ❌ Fail

---

## Automated Testing

### Unit Test Example

Create a file `test_qr_code.py`:

```python
import os
import pytest
from Qr_code import generate_qr_code

def test_qr_generation():
    """Test basic QR code generation"""
    test_file = "test_output.png"
    generate_qr_code("Test Data", test_file)
    assert os.path.exists(test_file)
    os.remove(test_file)  # Cleanup

def test_url_generation():
    """Test URL QR code generation"""
    test_file = "test_url_output.png"
    generate_qr_code("https://example.com", test_file)
    assert os.path.exists(test_file)
    assert os.path.getsize(test_file) > 0
    os.remove(test_file)  # Cleanup

def test_special_characters():
    """Test special characters in QR code"""
    test_file = "test_special.png"
    special_text = "!@#$%^&*()_+-={}[]|"
    generate_qr_code(special_text, test_file)
    assert os.path.exists(test_file)
    os.remove(test_file)  # Cleanup
```

Run with: `pytest test_qr_code.py`

---

## Integration Testing

### Test Case 9: Cross-Platform Compatibility

**Objective**: Verify the script works across different operating systems.

**Steps**:
1. Test on Windows
2. Test on macOS
3. Test on Linux
4. Verify generated QR codes are identical

**Expected Result**: 
- Script runs on all platforms
- Output is consistent across platforms

**Status**: ✅ Pass / ❌ Fail

---

### Test Case 10: QR Code Scanning

**Objective**: Test with multiple QR code scanning applications.

**Steps**:
1. Generate a QR code
2. Scan with iPhone Camera
3. Scan with Android Camera
4. Scan with dedicated QR scanner apps

**Expected Result**: 
- All scanners successfully read the QR code
- Content is accurate across all scanners

**Status**: ✅ Pass / ❌ Fail

---

## Performance Testing

### Test Case 11: Batch Generation

**Objective**: Test generating multiple QR codes in sequence.

**Steps**:
1. Create a loop to generate 100 QR codes
2. Measure execution time
3. Verify all files are created

**Expected Result**: 
- All 100 QR codes generate successfully
- Execution completes in reasonable time (<10 seconds)
- No memory leaks or errors

**Status**: ✅ Pass / ❌ Fail

---

## Known Issues

- None currently documented

## Bug Reporting

When reporting bugs, please include:
1. Python version
2. Operating system
3. Steps to reproduce
4. Expected vs actual behavior
5. Error messages (if any)
6. Sample input data

## Test Results Summary

| Test Case | Status | Date Tested | Tester | Notes |
|-----------|--------|-------------|--------|-------|
| TC1: Basic Generation | Pending | - | - | - |
| TC2: URL Generation | Pending | - | - | - |
| TC3: Special Characters | Pending | - | - | - |
| TC4: Long Text | Pending | - | - | - |
| TC5: Empty String | Pending | - | - | - |
| TC6: Custom Color | Pending | - | - | - |
| TC7: Error Correction | Pending | - | - | - |
| TC8: File Overwrite | Pending | - | - | - |
| TC9: Cross-Platform | Pending | - | - | - |
| TC10: QR Scanning | Pending | - | - | - |
| TC11: Batch Generation | Pending | - | - | - |

---

## Future Testing Improvements

1. Implement automated regression testing
2. Add performance benchmarking
3. Create visual comparison tests
4. Implement continuous integration testing
5. Add security testing for input validation

## Testing Checklist

- [ ] All manual test cases executed
- [ ] Automated tests passing
- [ ] Cross-platform testing completed
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Known issues logged
- [ ] Test results archived

---

**Last Updated**: [Current Date]  
**Test Framework Version**: Manual v1.0  
**Maintained By**: QA Team


