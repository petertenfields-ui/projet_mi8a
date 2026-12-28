import asyncio
from .capture_transfer import main
class RecordControl:
    def __init__(self):
        self.recording = False
        self.task = None
        self.start_event = asyncio.Event()
        self.stop_event = asyncio.Event()
        self.loop = None
    async def start(self):
        if self.recording:
            return
        self.recording = True
        self.stop_event.clear()
        self.task = asyncio.create_task(main())
        self.task.add_done_callback(self.done)
    def done(self, task):
        if task is not self.task or task.cancelled():
            return
        self.recording = False
        self.task = None
    def request_start(self):
        if self.loop:
            self.loop.call_soon_threadsafe(self.start_event.set)
    async def stop(self):
        if not self.recording:
            return
        self.recording = False
        if self.task:
            self.task.cancel()
            try:
                await self.task
            except asyncio.CancelledError:
                pass
        self.task = None
    async def wait(self):
        self.loop = asyncio.get_running_loop()
        while True:
            await self.start_event.wait()
            self.start_event.clear()
            await self.start()
controller = RecordControl()