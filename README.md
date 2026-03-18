# URL Validator

A simple Python script to validate if a given string is a valid URL by checking if it starts with "http://" or "https://".

## Requirements

- Python 3.x

## Usage

1. Clone or download the script.
2. Run the script using Python:

```bash
python "url validate.py"
```

## Example

The script includes an example usage:

```python
tanishq_url = "https://www.tanishq.co.in/"
if is_url(tanishq_url):
    print("The URL is valid.")
else:
    print("The URL is invalid.")
```

This will output: "The URL is valid."

## Function

- `is_url(text)`: Returns `True` if the text starts with "http://" or "https://", otherwise `False`.