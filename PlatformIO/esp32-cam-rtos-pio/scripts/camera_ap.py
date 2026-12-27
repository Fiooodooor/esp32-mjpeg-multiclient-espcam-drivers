"""Create a per-checkout WiFiManager AP password for PlatformIO camera builds."""

import os
from pathlib import Path
import secrets

Import("env")

header = Path(env.subst("$PROJECT_DIR")) / "include" / "camera_ap_local.h"
try:
    fd = os.open(header, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
except FileExistsError:
    pass  # Keep the existing password across rebuilds.
else:
    with os.fdopen(fd, "w", encoding="ascii") as output:
        output.write('#pragma once\n#define AP_PWD "' + secrets.token_hex(16) + '"\n')
