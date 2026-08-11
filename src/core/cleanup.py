import asyncio
import logging
from datetime import datetime, timezone, timedelta
from src.core.database import get_async_db_session
from src.repositories.token_repository import TokenRepository

logger = logging.getLogger(__name__)


async def cleanup_old_tokens():
    """Фоновая очистка старых токенов"""
    while True:
        await asyncio.sleep(3600)
        try:
            async for session in get_async_db_session():
                repo = TokenRepository(session)
                cutoff = datetime.now(timezone.utc) - timedelta(days=CLEANUP_DAYS)
                await repo.delete_old_tokens_repo(cutoff)
                await repo.commit()
                logger.info("Cleaned up old tokens")
        except Exception as e:
            logger.error(f"Cleanup failed: {e}")
