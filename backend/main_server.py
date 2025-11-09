import os
import uuid
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Important imports
from backend.master_agent_graph.orchestration_workflow import app_graph, get_initial_state
from backend.api.mock_external_servers import router as mock_api_router

app = FastAPI(title="Tata Capital Loan Agent API")
app.include_router(mock_api_router)
threads = {}

class ChatRequest(BaseModel):
    thread_id: Optional[str] = None
    customer_id: str
    message: str
    file_upload: Optional[bool] = False

LETTERS_DIR = "backend/generated_sanction_letters"
os.makedirs(LETTERS_DIR, exist_ok=True)

@app.get("/download/{file_name}")
async def download_file(file_name: str):
    file_path = os.path.join(LETTERS_DIR, file_name)
    if os.path.exists(file_path):
        return FileResponse(path=file_path, media_type='application/pdf', filename=file_name)
    raise HTTPException(status_code=404, detail="File not found")

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    thread_id = request.thread_id
    config = None

    if thread_id is None: # For the first message in a conversation
        thread_id = str(uuid.uuid4())
        config = {"configurable": {"thread_id": thread_id}}
        threads[thread_id] = config
        
        # We simply create the initial state with the user's message
        initial_state = get_initial_state(request.customer_id)
        initial_state['messages'].append(('user', request.message))
        
        # And let the AI agent handle everything from the start
        response = app_graph.invoke(initial_state, config)

    else: # For all subsequent messages
        if thread_id not in threads:
            raise HTTPException(status_code=404, detail="Thread not found")
        config = threads[thread_id]

        if request.file_upload:
            app_graph.update_state(config, {"salary_slip_provided": True})
            user_message = "I have uploaded the salary slip. Please proceed."
        else:
            user_message = request.message
        
        response = app_graph.invoke({"messages": [("user", user_message)]}, config)

    final_message = response["messages"][-1]
    content = final_message.content

    return {"thread_id": thread_id, "response": content}