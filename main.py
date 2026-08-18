import asyncio
import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError

from src.core.api_config import HOST, PORT
from src.core.cleanup import cleanup_old_tokens
from src.exceptions.system_errors import internal_server_error
from src.routers import include_routers
from src.core.database import migration_check
from src.core import api_config

logging.basicConfig(level=logging.INFO, filename='./reg&login_system.log', filemode='a',
                    format="%(asctime)s %(levelname)s %(message)s")


@asynccontextmanager
async def lifespan(myapp: FastAPI):
    logging.info("Starting up application...")
    asyncio.create_task(cleanup_old_tokens())
    logging.info("Token cleanup task started")
    yield
    logging.info("Shutting down application...")


app = FastAPI(title=api_config.PROJECT_NAME,
              lifespan=lifespan)


@app.exception_handler(OperationalError)
async def handle_db_error():
    return JSONResponse(
        status_code=503,
        content={"detail": "Database unavailable"}
    )

@app.exception_handler(Exception)
async def handle_all_exceptions(request: Request, exc: Exception):
    internal_server_error(exc)


include_routers(app)

if __name__ == '__main__':
    migration_check()
    uvicorn.run("main:app", host=HOST, port=PORT, reload=True)
