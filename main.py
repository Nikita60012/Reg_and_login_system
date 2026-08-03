import logging
import uvicorn
from fastapi import FastAPI
from pywin.dialogs import login

from src.settings import api_config

logging.basicConfig(level=logging.INFO, filename='reg&login_system.log', filemode='a',
                    format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI(title=api_config.PROJECT_NAME)


if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

app.include_router(login.router)