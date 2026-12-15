import asyncio
import aiosqlite

DB_NAME = 'travel_EG.sql'


async def main():
    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute('SELECT * FROM users')

        rows = await cursor.fetchall()

        for row in rows:
            print(row)

        await cursor.close()


asyncio.run(main())