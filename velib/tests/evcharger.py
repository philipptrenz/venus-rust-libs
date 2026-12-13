"""A dummy evcharger on the session bus, made with aiovelib, for velib's tests. Prints "ready"
once registered. An optional argument, a JSON object of paths and values, sets them before.
Each line on stdin, such an object, changes these values in one ItemsChanged."""
import asyncio
import json
import sys

try:
	from dbus_fast.aio import MessageBus
except ImportError:
	from dbus_next.aio import MessageBus
from aiovelib.service import Service, IntegerItem, DoubleItem, TextItem

class Delayed(IntegerItem):
	""" Takes a write after 0.5 s and returns 1, as dbus-mqtt-integrations does for the EVCS. """
	def set_value(self, v):
		asyncio.get_running_loop().call_later(0.5, self.set_local_value, v)
		return 1

async def main():
	bus = await MessageBus().connect()
	service = Service(bus, sys.argv[1])
	service.add_item(IntegerItem('/Status', 1))
	service.add_item(DoubleItem('/Ac/Power', 1380.5))
	service.add_item(DoubleItem('/Ac/Energy/Forward', None))
	service.add_item(TextItem('/CustomName', 'Garage', writeable=True))
	service.add_item(IntegerItem('/SetCurrent', 6, writeable=True, onchange=lambda v: 6 <= v <= 16))
	service.add_item(Delayed('/StartStop', 0, writeable=True))
	with service as s:
		for path, value in json.loads(sys.argv[2] if len(sys.argv) > 2 else '{}').items():
			s[path] = value
	await service.register()
	print('ready', flush=True)

	loop = asyncio.get_running_loop()
	while line := await loop.run_in_executor(None, sys.stdin.readline):
		with service as s:
			for path, value in json.loads(line).items():
				s[path] = value

asyncio.run(main())
