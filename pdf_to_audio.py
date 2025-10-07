import PyPDF2
import pyttsx3

def pdf_to_audio(pdf_path, start_page=0):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            num_pages = len(reader.pages)
            print(f"📄 Total Pages in PDF: {num_pages}")

            
            speaker = pyttsx3.init()

            for page_num in range(start_page, num_pages):
                text = reader.pages[page_num].extract_text()
                if text:
                    print(f"🔊 Reading page {page_num + 1}...")
                    speaker.say(text)
                    speaker.runAndWait()
                else:
                    print(f"⚠️ No readable text found on page {page_num + 1}")

            speaker.stop()
            print("✅ Finished converting PDF to audio.")
    
    except FileNotFoundError:
        print("❌ PDF file not found. Please check the path.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")

pdf_path = "sample.pdf"
pdf_to_audio(pdf_path)
