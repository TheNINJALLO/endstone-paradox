# Release notes: 2.0.6

## 2.0.6 / Endstone 0.11.19 / Bedrock 26.71

Paradox 2.0.6 targets Endstone 0.11.19 and Bedrock Dedicated Server 1.26.71.1 (26.71, protocol 2259) on Linux and Windows x86-64.

The native plugin now uses the 0.11.19 SDK. Packet inspection accepts the new server version and rejects 26.70 even though the protocol number is unchanged. The packet decoders and enforcement settings are unchanged.

Stop the server and back up the world and `plugins/paradox`. Replace the existing plugin with the single binary for your platform. Keep `config.toml` and `paradox.db`. Check `ac-about` and the startup log for protocol support.

Each platform package includes a validation record with the binary SHA-256 and disposable server checks. The tests cover loading, authenticated commands, persistence and shutdown. Connected-player and gameplay checks remain outstanding.

## 2.0.5 / Endstone 0.11.17 / Bedrock 26.70

Update the SDK pin and protocol 2259 codecs while retaining bounded inspection. Both native builds, native tests and all 17 disposable server checks per platform passed. See [validation](https://github.com/TheNINJALLO/endstone-paradox/blob/main/native/VALIDATION-0.11.17.md). Replace the old native binary while stopped and preserve plugins/paradox. Connected-client acceptance for this candidate remains untested.

# Paradox 2.0.4 - Endstone 0.11.16

Compatibility candidate for BDS 1.26.65.1 / protocol 2225. Rebuild against SDK commit `23cb5758bdc070888cb89ecd1541ef25c4305b5c`, retain the reviewed wire decoder, and update the runtime gate and official binary fingerprints. Both platform builds and CTest passed. Each exact CI binary passed all 17 disposable BDS runtime checks. Qualified binary bytes are preserved when packaging the release; retail client and complete anti-cheat acceptance remain unqualified. Earlier release evidence follows unchanged.

# Paradox 2.0.3 — Endstone 0.11.15

Rebuilt for BDS 1.26.60.6 / protocol 2225 and the exact Endstone 0.11.15 SDK. Updated all inspected packet types to the 2225 schema and preserved decoder limits and unsupported-runtime safeguards. Both native CI builds/tests passed in [run 41569229273](https://github.com/TheNINJALLO/endstone-paradox/actions/runs/41569229273). Both release binaries passed 17 disposable-server checks. The Linux release binary also passed a connected-client check and independent decoding of 84 actual native packet payloads. Windows connected-client, retail/full anti-cheat and network-impairment acceptance remain pending.

The Linux release retains its exact locally qualified binary; the Windows DLL comes from the successful CI run. Release-documentation changes preserve runtime sources. Exact hashes and scope are in `native/validation-endstone-0.11.15.json` and `native/validation-windows-endstone-0.11.15.json`. Preserve existing configuration and databases when replacing the plugin, then fully restart.

# Endstone 0.11.14 compatibility check — 2026-10-12

Paradox Native 2.0.2 targets Endstone 0.11.14 / SDK `03f4189b1535af0870861748fc569f6deac0ad65` and BDS 1.26.52.3 / protocol 2193. Linux native compilation and CTest passed. The disposable live smoke passed all 18 checks: native startup, protocol/module status, web authentication and invalid input, queued command execution, SQLite persistence, and clean shutdown. The pinned and hardened protocol compiler/schema are unchanged. Optional httplib Zstd auto-detection is disabled so builds use their declared dependencies. Windows compilation and connected-client acceptance were not run for this update.

Artifact identity: `native/validation-endstone-0.11.14.json`. Earlier validation follows.

Paradox 2.0.1 is the stable native C++ release for Endstone 0.11.11 and BDS 1.26.51.1 / protocol 2193, with Windows x86-64 and Linux x86-64 packages.

Upgrade from the 2.0.0 preview: connected-client testing exposed a command authorization bug. Endstone wraps command senders; the preview could mistake a wrapped player for the console. This release uses the supported `asPlayer()` / `asConsole()` accessors and denies unrecognized senders. Ordinary players cannot change enforcement settings, while explicitly authorized staff can. Player-only commands now work through the same wrapper.

- Initializes connection activity and detection grace periods before the join callback, preventing premature AFK notices and enforcement during spawn.
- Uses supported actor accessors for combat and knockback events, with null checks for absent damage sources.
- Retains the preview's C++ hooks, 54-module audit, SQLite migration backup, native forms and authenticated dashboard, based on upstream Visual1mpact Paradox through v6.9.1.
- Keeps movement/aim/pathing heuristics observational and suspends corroborated detection during lag, unloaded terrain and transitions. No automatic bans.
- Adds a reproducible two-client BDS acceptance harness with isolated latency, jitter, loss, outage and server-stall fixtures, plus gameplay and enforcement positive controls.

Validation: the local Windows/Linux native regressions pass, plus 17 BDS integration checks on each platform and all connected-client assertions (72 Linux, 66 Windows). The extra Linux assertions cover forced server-stall recovery. These scripted clients send real movement, commands, inventory, combat and form packets. Exact scope and machine-readable records are in `native/VALIDATION.md`. Scripted clients do not reproduce every retail controller, touch, vehicle or custom-item interaction, and no finite suite establishes zero false positives.

The supplied stripped Linux binary cannot yield full private DWARF ABI headers; this plugin uses Endstone's supported C++ ABI and existing server hooks. Grave protection, container inspection and hopper/piston coverage have documented API limits. Review `native/MIGRATION.md` and `native/MODULE_AUDIT.md` before deployment.

Migration: stop the server, back up `plugins/paradox`, remove/uninstall the old Paradox Python wheel, and install exactly one native binary. Keep the existing data folder. Do not run the Python and C++ versions together. BDS binaries are not included.

Documentation: [installation](https://theninjallo.github.io/endstone-paradox/#/gettingstarted), [configuration](https://theninjallo.github.io/endstone-paradox/#/configuration), [commands and permissions](https://theninjallo.github.io/endstone-paradox/#/commands/moderation), [all 54 modules](https://theninjallo.github.io/endstone-paradox/#/modules/overview), and [validation details](https://theninjallo.github.io/endstone-paradox/#/validation).
