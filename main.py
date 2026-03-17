from fastapi import FastAPI, UploadFile, File, HTTPException
from PyPDF2 import PdfReader
from groq import Groq
import io, os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(title="AI Academic PDF Summarizer")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@app.post("/summarize-pdf")
async def summarize_pdf(file: UploadFile = File(...)):
    # 1. Check if the file is a PDF
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")

    try:
        # 2. Read the PDF content
        content = await file.read()
        pdf_reader = PdfReader(io.BytesIO(content))

        # 3. Extract text from the first 5 pages (to avoid hitting API limits)
        extracted_text = ""
        for page in pdf_reader.pages[:5]:
            extracted_text += page.extract_text() + "\n"

        if len(extracted_text.strip()) < 100:
            raise HTTPException(status_code=400, detail="The PDF is empty or contains too little text.")

        # 4. Send the extracted text to Groq AI
        completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an academic exam creator. Analyze the provided text and generate "
                        "5 high-quality multiple-choice or open-ended questions to test a student's knowledge.\n"
                        "RULES:\n"
                        "1. Each question must be challenging and cover a key concept.\n"
                        "2. Provide the correct answer in parentheses at the end of each question like this: (Answer: ...).\n"
                        "3. DO NOT summarize the text. Only provide the questions.\n"
                        "4. Output must be in English."
)
                },
                {"role": "user", "content": extracted_text[:4000]}  # Limit to ~4000 chars for safety
            ],
            model="llama-3.1-8b-instant",
            temperature=0.3
        )

        return {
            "filename": file.filename,
            "analysis": completion.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)