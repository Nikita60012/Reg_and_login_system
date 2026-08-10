import logging
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError

from src.core.database import migration_check
from src.core import api_config
from src.routers.user_router import router as user_router
from src.routers.admin_router import router as admin_router
from src.routers.auth_router import router as auth_router

logging.basicConfig(level=logging.INFO, filename='./reg&login_system.log', filemode='a',
                    format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI(title=api_config.PROJECT_NAME)

@app.exception_handler(OperationalError)
async def handle_db_error():
    return JSONResponse(
        status_code=503,
        content={"detail": "Database unavailable"}
    )

if __name__ == '__main__':
    migration_check()
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

app.include_router(user_router)
app.include_router(admin_router)
app.include_router(auth_router)