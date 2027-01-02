import asyncio
from .capture_transfer import main
class RecordControl:
    def __init__(self):
        '''Initialise l'état de capture et les événements asyncio.'''
        self.recording = False
        self.task = None
        self.toggle_event = asyncio.Event()
        self.stop_event = asyncio.Event()
        self.loop = None
    async def start(self):
        '''Lance la tâche de capture audio si inactive.'''
        if self.recording:
            return
        self.recording = True
        self.stop_event.clear()
        self.task = asyncio.create_task(main())
        self.task.add_done_callback(self.done)
    def done(self, task):
        '''Réinitialise l'état quand la tâche se termine.'''
        if task is not self.task or task.cancelled():
            return
        self.recording = False
        self.task = None
    def request_toggle(self):
        '''Déclenche un démarrage thread-safe (ex. bouton GPIO).'''
        if self.loop:
            self.loop.call_soon_threadsafe(self.toggle_event.set)
    async def stop(self):
        '''Annule et attend la fin de la tâche en cours.'''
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
        '''Boucle d'attente des demandes de démarrage.'''
        self.loop = asyncio.get_running_loop()
        while True:
            await self.toggle_event.wait()
            self.toggle_event.clear()
            await self.toggle()
    async def toggle(self):
        '''Change l'état du controlleur après pression du bouton.'''
        if self.recording:
            await self.stop()
        else:
            await self.start()
controller = RecordControl()
