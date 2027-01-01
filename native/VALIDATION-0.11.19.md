# Paradox 2.0.6 verification

The SDK revision is `25983c3ab0504aff5f6eaa0b08b3b50693db3c28`. The official BDS 1.26.71.1 ZIP and executable hashes for both platforms are pinned in [references.lock.json](references.lock.json).

The [native workflow](https://github.com/TheNINJALLO/endstone-paradox/actions/workflows/native.yml) runs CTest and starts a dedicated server on Linux and Windows. The release job verifies the tested source, the runtime checks and the SHA-256 of each packaged library. See the corresponding `paradox-runtime-linux.json` or `paradox-runtime-windows.json` release asset for the results. These checks run without a connected player.
