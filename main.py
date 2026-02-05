"""
IncuXai Certificate Generation API
Self-hosted Bannerbear replacement using Playwright for HTML to PNG rendering
"""

import os
import base64
from io import BytesIO
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from playwright.async_api import async_playwright
from typing import Optional

app = FastAPI(
    title="IncuXai Certificate Generator",
    description="Self-hosted certificate generation API using Playwright",
    version="1.0.0"
)

# Path to the certificate background image
BACKGROUND_IMAGE_PATH = os.path.join(os.path.dirname(__file__), "certificate_background.jpg")


class CertificateRequest(BaseModel):
    """Request model for certificate generation"""
    student_name: str


def get_certificate_html(student_name: str, background_base64: str) -> str:
    """
    Generate HTML with the certificate background and student name overlay.
    The name is positioned exactly over the blank line on the certificate.
    """
    return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        html, body {{
            width: 1024px;
            height: 726px;
            overflow: hidden;
        }}
        
        .certificate-container {{
            width: 1024px;
            height: 726px;
            position: relative;
            background-image: url('data:image/jpeg;base64,{background_base64}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        
        .student-name {{
            position: absolute;
            top: 310px;
            left: 0;
            right: 0;
            text-align: center;
            font-family: 'Great Vibes', cursive;
            font-size: 48px;
            color: #1a3a5c;
            pointer-events: none;
        }}
    </style>
</head>
<body>
    <div class="certificate-container">
        <div class="student-name">{student_name}</div>
    </div>
</body>
</html>
"""


async def render_html_to_png(html: str, width: int = 1024, height: int = 726) -> bytes:
    """
    Render HTML content to PNG using Playwright headless browser.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(
            viewport={"width": width, "height": height},
            device_scale_factor=2.0  # High quality output
        )
        
        await page.set_content(html, wait_until="networkidle")
        await page.wait_for_timeout(1000)  # Wait for fonts to load
        
        screenshot = await page.screenshot(type="png", full_page=False)
        await browser.close()
        
        return screenshot


@app.get("/")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "IncuXai Certificate Generator",
        "version": "1.0.0"
    }


@app.post("/generate-certificate")
async def generate_certificate(request: CertificateRequest):
    """
    Generate a certificate PNG with the student name overlaid on the template.
    
    Returns the PNG as a StreamingResponse for direct download in Make.com.
    """
    try:
        # Check if background image exists
        if not os.path.exists(BACKGROUND_IMAGE_PATH):
            raise HTTPException(
                status_code=500,
                detail=f"Certificate background image not found at {BACKGROUND_IMAGE_PATH}"
            )
        
        # Read and encode the background image
        with open(BACKGROUND_IMAGE_PATH, "rb") as f:
            background_base64 = base64.b64encode(f.read()).decode("utf-8")
        
        # Generate HTML with student name
        html = get_certificate_html(request.student_name, background_base64)
        
        # Render to PNG
        png_bytes = await render_html_to_png(html)
        
        # Create filename
        safe_name = request.student_name.replace(" ", "_").replace("/", "_")
        filename = f"certificate_{safe_name}.png"
        
        # Return as StreamingResponse for Make.com compatibility
        return StreamingResponse(
            BytesIO(png_bytes),
            media_type="image/png",
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"'
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
