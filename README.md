# venus-rust-libs

Rust libraries for [Venus OS](https://github.com/victronenergy/venus/wiki):

- [velib](./velib): Venus OS D-Bus services through the item API
  (`com.victronenergy.BusItem`).
  See the [D-Bus API](https://github.com/victronenergy/venus/wiki/dbus-api).
- [s2-evse](./s2-evse): an [S2](https://docs.s2standard.org) resource manager
  for an EVSE, without I/O. A transport, such as the
  [Venus OS D-Bus S2 interface](https://github.com/victronenergy/venus/wiki/Venus-OS-D%E2%80%90Bus-S2-Interface)
  that velib provides, carries the messages.

## License

MIT, per crate: [velib](./velib/LICENSE), [s2-evse](./s2-evse/LICENSE).
