import asyncio
from aiolimiter import AsyncLimiter

class ThrottledLLM:
    def __init__(self, llm, max_calls_per_minute: int = 60):
        self.llm = llm
        self.limiter = AsyncLimiter(max_calls_per_minute, time_period=60)

    async def ainvoke(self, prompt, **kwargs):
        async with self.limiter:
            return await self.llm.ainvoke(prompt, **kwargs)

    def invoke(self, prompt, **kwargs):
        return self.llm.invoke(prompt, **kwargs)

    def stream(self, *a, **kw):
        return getattr(self.llm, "stream")(*a, **kw)

    async def astream(self, *a, **kw):
        return await getattr(self.llm, "astream")(*a, **kw)

    def __getattr__(self, attr):
        return getattr(self.llm, attr)