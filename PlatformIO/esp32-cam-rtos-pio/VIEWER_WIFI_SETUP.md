# Local viewer Wi-Fi configuration

Copy `include/viewer_wifi_local.example.h` to `include/viewer_wifi_local.h` and set your new SSID and password locally. The local header is ignored by Git. Both TFT and CVBS viewer builds use this configuration. Without it, the defaults are empty; you can also supply the macros through your own private build configuration.

Do not commit the local header or publish binaries, debug logs, or build artifacts containing network credentials. If an earlier credential was exposed, rotate it everywhere it was used; removing it from current source does not revoke it or remove Git history. Configure the stream host independently for your network.

## Camera setup portal

The camera uses a separate password for the WiFiManager access point named
`configurator`. The first PlatformIO camera build generates a random password
in `include/camera_ap_local.h` and subsequent builds reuse it. Read it locally
when connecting to the setup portal. To rotate it, delete that file, rebuild
and flash the camera. For builds outside PlatformIO, create this header with
a private `AP_PWD` string (8 to 63 bytes) or define the macro privately.

Changing these files does not change the router password. Rotate the exposed
network password on the router, update the viewers and reconnect the camera
using WiFiManager. Keep the two passwords distinct.
