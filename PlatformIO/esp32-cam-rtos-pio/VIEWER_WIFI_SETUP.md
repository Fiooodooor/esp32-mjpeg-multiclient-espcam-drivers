# Local viewer Wi-Fi configuration

Copy `include/viewer_wifi_local.example.h` to `include/viewer_wifi_local.h` and set your new SSID and password locally. The local header is ignored by Git. Both TFT and CVBS viewer builds use this configuration. Without it, the defaults are empty; you can also supply the macros through your own private build configuration. Camera targets are not changed.

Do not commit the local header or publish binaries, debug logs, or build artifacts containing network credentials. If an earlier credential was exposed, rotate it everywhere it was used; removing it from current source does not revoke it or remove Git history. Configure the stream host independently for your network.
