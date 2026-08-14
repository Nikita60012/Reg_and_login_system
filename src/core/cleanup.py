import asyncio
import logging
from datetime import datetime, timezone, timedelta

from src.core.api_config import CLEANUP_DAYS
from src.exceptions.validation_errors import cleanup_failed
from src.core.database import get_async_db_session
from src.repositories.token_repository import TokenRepository

logger = logging.getLogger(__name__)


async def cleanup_old_tokens():
    while True:
        await asyncio.sleep(3600)
        try:
            async for session in get_async_db_session():
                repo = TokenRepository(session)
                cutoff = datetime.now(timezone.utc) - timedelta(days=CLEANUP_DAYS)
                await repo.delete_all_old_tokens_repo(cutoff)
                await repo.commit()
                logger.info("Cleaned up old tokens")
        except Exception as e:
            cleanup_failed(e, logger)
