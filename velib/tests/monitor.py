"""Follows a service with aiovelib's Monitor, for velib's tests. Prints "ready", then a JSON
line of values per event: all items when the service appears, the changed ones per
ItemsChanged."""
import asyncio
import json
import sys

try:
	from dbus_fast.aio import MessageBus
except ImportError:
	from dbus_next.aio import MessageBus
from aiovelib.client import Monitor, Service, ServiceHandler

class Followed(Service, ServiceHandler):
	servicetype = sys.argv[1]

def show(values):
	print(json.dumps(values, sort_keys=True), flush=True)

class Shown(Monitor):
	async def serviceAdded(self, service):
		show({path: item.value for path, item in service.values.items()})

	def itemsChanged(self, service, values):
		show({path: None if v == [] else v for path, v in values.items()})

async def main():
	bus = await MessageBus().connect()
	await Shown.create(bus)
	print('ready', flush=True)
	await asyncio.Event().wait()

asyncio.run(main())
