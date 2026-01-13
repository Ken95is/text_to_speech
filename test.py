# ttsforfree.py
import time, requests
import PyPDF2


def tts_for_free(text, voice_id, api_key, base_url="https://api.ttsforfree.com",
                 pitch=0, max_wait_ms=60000, interval_ms=1500):
    r = requests.post(f"{base_url}/api/tts/createby",
                      headers={"X-API-Key": api_key, "Content-Type": "application/json"},
                      json={"Texts": text, "Voice": voice_id, "Pitch": pitch,
                            "ConnectionId": "", "CallbackUrl": ""})
    data = r.json()
    if not r.ok or "Id" not in data:
        raise RuntimeError(data.get("Message", f"Create failed: {r.status_code}"))
    job_id = data["Id"]

    start = time.time()
    while (time.time() - start) * 1000 < max_wait_ms:
        s = requests.get(f"{base_url}/api/tts/status/{job_id}", headers={"X-API-Key": api_key}).json()
        if s.get("Status") == "SUCCESS" and s.get("Data"):
            return s['Data']
        if s.get("Status") == "ERROR":
            raise RuntimeError(s.get("Message", "TTS failed"))
        time.sleep(interval_ms / 1000.0)
    raise TimeoutError("Timeout waiting for job")

def readpdf():
    text = ''
    with open('pdf-test.pdf', 'rb') as pdf_file:
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

text = readpdf()

url = tts_for_free(text, "v1:acypI4VhcwSwxtyB2CeGPZ2yb0MC4k7BRuG3UwWMzZQUl-GL_7Vbu09DkdZT", 'd2340ca3-ab63-42e2-acb9-d7b4a59f20de', )
# Example:
# url = tts_for_free("hello", "v1:xxx", "YOUR_API_KEY")
# print("Audio:", url)
# # Download:
open("out.mp3", "wb").write(requests.get(url).content)