# Endstone 0.11.17 compatibility candidate

Target: BDS 1.26.70.3, protocol 2259, Endstone SDK 8504e04d2660d616a33fbe0730419e357f27d840, plugin 2.0.5.

Packet inspection uses bedrock-protocol 96f1e234d1076fd153cc8484c488b34082c3f000 and its explicit protocol 2259 serializers. Bounded list/map allocations and recursive NBT/datastore checks are retained. The compiler and bounded patches generate successfully locally.

The Windows/Linux native workflow must build, run the native regression suite and qualify a disposable official BDS before binaries are accepted. Historical 0.11.16 validation files are retained as historical evidence and do not qualify this candidate. No connected client has been tested for this candidate.
