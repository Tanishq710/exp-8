def is_url(text):
    if text.startswith("http://") or text.startswith("https://"):
        return True
    else:
        return False
    
# Example usage:
tanishq_url="https://www.tanishq.co.in/"
if is_url(tanishq_url):
    print("The URL is valid.")
else:    print("The URL is invalid.")