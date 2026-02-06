import asyncio
import os
from collections import deque

import httpx
from camel_converter import dict_to_snake
from rich.console import Console

from api import SnowflakeResponse

console = Console()

from dotenv import load_dotenv

load_dotenv()


BASE_URL = f"https://{os.getenv('SNOWFLAKE_ACCOUNT')}.snowflakecomputing.com/api/v2/statements"


async def run_statement(sql_stmt:str) -> SnowflakeResponse:

    post_headers ={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('SNOWFLAKE_PAT')}"
    }

    async with httpx.AsyncClient(headers=post_headers) as client:
        response = await client.post(BASE_URL, json={"statement": sql_stmt})
        response.raise_for_status()
        return SnowflakeResponse(**dict_to_snake(response.json()))


async def main(cmds: deque[str]) -> None:
    while cmds:
        console.log(await run_sql(cmds.popleft()))


async def run_sql(current_cmd: str) -> SnowflakeResponse:
    console.log(f'{current_cmd=}')
    return await run_statement(current_cmd)


if __name__ == '__main__':
    cmds = deque([
        "SELECT 1",
        "SELECT CURRENT_TIMESTAMP()",
        "SHOW USERS"
    ])
    asyncio.run(main(cmds))

