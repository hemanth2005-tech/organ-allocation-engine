import asyncio
from datetime import datetime, timedelta, timezone
from sqlalchemy import update
from app.database import async_session_maker
from app.models import Organ

async def expire_organs_worker():
    print("🕒 Ticking Clock started: Monitoring organ viability...")
    while True:
        try:
            async with async_session_maker() as session:
                expiration_time = datetime.now(timezone.utc) - timedelta(minutes=5)
                
                stmt = (
                    update(Organ)
                    .where(Organ.status == 'Available')
                    .where(Organ.harvest_timestamp < expiration_time)
                    .values(status='Expired')
                )
                result = await session.execute(stmt)
                await session.commit()
                
                if result.rowcount > 0:
                    print(f"\n⚠️ ALERT: {result.rowcount} organ(s) marked as Expired due to cold ischemia limits!\n")
        except asyncio.CancelledError:
            print("🛑 Viability worker stopped gracefully.")
            break
        except Exception as e:
            print(f"Task warning (reconnecting next cycle): {e}")
            
        await asyncio.sleep(30)
