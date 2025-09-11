from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from analyzers.registry import registry

app = FastAPI()

# Allow Chrome Extension to access this locally
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local development
    allow_credentials=False,  # Must be False when allow_origins is ["*"]
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

@app.get("/analyzers")
async def list_analyzers():
    """Get list of all available analyzers"""
    return {"analyzers": registry.list_analyzers()}

@app.post("/analyze/{analyzer_key}")
async def analyze(request: Request, analyzer_key: str):
    """Analyze text using a specific analyzer"""
    data = await request.json()
    text = data.get("text", "")
    
    if not text:
        raise HTTPException(status_code=400, detail="No text provided")
    
    try:
        analyzer = registry.get_analyzer(analyzer_key)
        result = await analyzer.analyze(text)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

# Legacy endpoint for backward compatibility
@app.post("/analyze")
async def analyze_legacy(request: Request):
    """Legacy endpoint that defaults to AI detector"""
    data = await request.json()
    text = data.get("text", "")
    
    if not text:
        raise HTTPException(status_code=400, detail="No text provided")
    
    try:
        analyzer = registry.get_analyzer("ai_detector")
        result = await analyzer.analyze(text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
