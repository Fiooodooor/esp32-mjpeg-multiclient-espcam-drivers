#pragma once

#define AP_SSID "configurator"
#ifndef AP_PWD
#include "camera_ap_local.h"
#endif
static_assert(sizeof(AP_PWD) >= 9 && sizeof(AP_PWD) <= 64,
              "Camera AP password must contain 8 to 63 bytes");
