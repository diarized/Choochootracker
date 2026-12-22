#!/bin/sh

PAK_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
LOG_DIR=${LOGS_PATH:-$PAK_DIR}

mkdir -p "$LOG_DIR"
cd "$PAK_DIR" || exit 1

exec >>"$LOG_DIR/ChooChooTracker.txt" 2>&1
export CCT_NEXTUI=1
# NextUI's default ALSA route can fail while the capture-only UAC1 gadget is active.
if [ -z "${AUDIODEV:-}" ] && [ -L /sys/kernel/config/usb_gadget/g1/configs/c.1/uac1.usb0 ]; then
    export AUDIODEV=plughw:CARD=audiocodec,DEV=0
fi
# The built-in TrimUI and Anbernic H700 pads share one button layout. SDL names
# their buttons by Xbox position, but the labels are Nintendo's. Keep EDIT on the
# physical A button.
PAD_LAYOUT="a:b1,b:b0,x:b3,y:b2,back:b6,start:b7,guide:b8,leftshoulder:b4,rightshoulder:b5,leftstick:b9,rightstick:b10,lefttrigger:a2,righttrigger:a5,leftx:a0,lefty:a1,rightx:a3,righty:a4,dpup:h0.1,dpright:h0.2,dpdown:h0.4,dpleft:h0.8,platform:Linux,"
export SDL_GAMECONTROLLERCONFIG="${SDL_GAMECONTROLLERCONFIG:+$SDL_GAMECONTROLLERCONFIG
}030003f05e0400008e02000014010000,TRIMUI Player1,$PAD_LAYOUT
19000000010000000100000000016e01,ANBERNIC-keys,$PAD_LAYOUT"
exec ./choochootracker.aarch64
