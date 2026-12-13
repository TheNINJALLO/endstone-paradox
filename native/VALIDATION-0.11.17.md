# Endstone 0.11.17 compatibility validation

Paradox 2.0.5 targets BDS 1.26.70.3 and protocol 2259 with Endstone SDK 8504e04d2660d616a33fbe0730419e357f27d840.

Both Windows and Linux native builds, CTest and all 17 disposable server checks passed in https://github.com/TheNINJALLO/endstone-paradox/actions/runs/49175783720. Exact qualified source: 0395f863bb1257a1fa2d985dfea7153f80107c11. The downloaded artifact archives were verified against GitHub's SHA-256 digests, and each binary matches its runtime qualification record.

Checks cover native loading, supported protocol, authenticated status/commands, rejected invalid requests, queued native command execution, SQLite persistence and clean shutdown. The native suite also exercises protocol parsing, bounded inspection, truncation and malformed payloads. Packet inspection uses bedrock-protocol 96f1e234d1076fd153cc8484c488b34082c3f000 and explicit protocol 2259 serializers.

No connected client was used for this candidate. Older 0.11.16 and 0.11.15 records remain historical. Documentation-only follow-up changes do not alter the qualified native sources.
