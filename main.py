import PyPDF2
from gtts import gTTS


def convert_pdf_to_audio(pdf_path, audio_path):
    with open(pdf_path, 'rb') as pdf_file:
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        text = ''

        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text()
        print(text)

        tts = gTTS(text=text, lang='en')
        tts.save(audio_path)


convert_pdf_to_audio('pdf-test.pdf', 'audio.mp3')
