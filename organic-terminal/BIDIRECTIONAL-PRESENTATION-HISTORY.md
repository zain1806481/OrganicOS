# OrganicOS — bidirectional desktop presentation and Android wallpaper integration

**Shane Collins · Engineering review December 15, 2026**

The Organic OS workstation extends the [Parallax Computing](PARALLAX-COMPUTING.md) presentation principle in two directions. Linux desktop streams can become Android wallpaper or television screensavers, and a physical Android device can become the live Linux desktop background while retaining an independent foreground control channel.

## Earlier origins and the Omarchy Experiment

The project lead recalls first developing these presentation principles through NovaCore's headless Ubuntu/Ollama server and remote Windows desktop integration, including Moonlight in Windows wallpaper. Omarchy was a later recreation and extension. The precise earlier Windows-side dates remain to be established from original files. The wider conceptual origin is preserved in the [January 2025 Organic Quantum AI OS archive](../docs/history/organic-quantum-ai-os/README.md).

## Linux to Android: Apollo, Sunshine and Moonlight Nebula

September 9 records document a separate Apollo Nebula/Supernova service on Omarchy and a native rebuild correcting missing Wayland capture timestamps. Its original software-encoding test established initialization and service response; later P620 work is a separate development stage.

September 11 records document the Samsung Galaxy S25 Ultra using Moonlight Nebula's Android live wallpaper service. A stale application selection caused a host lookup error; after correction, the stream connected, hardware decoding started and successive home-screen captures showed changing desktop content behind the Android icons.

September 19 records document Moonlight Nebula's Android TV Dream integration. On September 26, an Apollo pairing control-flow correction was built and live Onn pairing completed and persisted; no pairing authentication or cryptographic check was removed.

September 27 records describe an additional Apollo host with a dedicated nested Hyprland desktop, separate pairing state and private virtual keyboard/pointer routing. The recorded Onn playback used P620 HEVC NVENC; a keyboard test delivered input to the private session without replacing the original phone host. The private desktop gained its own Omarchy shell and animated wallpaper. The Onn Dream screensaver was then verified streaming that desktop.

These are historical observations, not a fresh test of the phone wallpaper or private nested session. The December 15 inspection confirmed that the primary Apollo/Supernova and Sunshine services were both running. Dedicated session persistence and broader input support remain separate engineering work.

## Android to Linux: a physical device as the desktop background

The September 28–30 Nebula Mirror theme and USB capture research implements another direction of presentation. Earlier versions used scrcpy windows as the background. The current implementation deliberately separates the video feed from the control session:

```text
Physical Onn Android device
   HDMI -> UltraSemi USB capture -> FFmpeg -> two FIFO streams
                                           -> mpv display 1
                                           -> mpv display 2
                                                -> Hyprland background layer

   USB/ADB -> independent scrcpy control window -> keyboard and mouse input

   HDMI audio -> separate audio bridge -> desktop audio output
```

The custom Hyprland window-wrapper integration assigns a fullscreen background window to each monitor. The Nebula Mirror theme owns the capture service's lifecycle; other themes need not display the capture feed. Independent control uses an ordinary resizable scrcpy window with SDK keyboard and mouse input, without needing to replace the capture wallpaper.

A September engineering record describes the transition away from redundant background scrcpy instances, separate HDMI audio, a correction to a paused-player condition that could block the shared feed, and an independent picture-in-picture control window. The theme hook and service condition were historically tested by switching away and back. Actual reboot behavior was not established by that test.

## Current control configuration

The installed Lua configuration defines the following chords when the Nebula Mirror theme is selected:

| Shortcut | Configured action |
| --- | --- |
| Super+B | Toggle the original Onn control window |
| Super+B+1 | Toggle the Onn 4K Pro control window |
| Super+B+2 | Toggle the Samsung phone control window |

The helper uses a lock to prevent duplicate launches, identifies the target device, creates a 480x270 scrcpy window, and configures floating window placement and resizing. The second and third device bindings are configuration evidence; their current connectivity was not tested.

## December 15 live verification

- Nebula Mirror was the selected theme.
- The UltraSemi USB capture device was enumerated.
- The capture and HDMI audio services were active.
- Both independent mpv instances reported 1280x720 video and pause=false.
- Both playback positions advanced by one second during a read-only one-second interval.
- The original rooted Onn device was connected over USB, as documented in the [heterogeneous computing chapter](HETEROGENEOUS-COMPUTING-HISTORY.md).
- The installed control helper and shortcut definitions were inspected without launching or closing a window.

This establishes a live presentation pipeline; it does not establish fresh audiovisual synchronization measurements or a current control-window interaction test. A user-provided photograph showed Nebula Home alongside the Linux panel, but the image has not been publicly uploaded.

## Architectural significance

The device performing the application work and the environment presenting that work do not have to be identical. The Android node retains its own operating system and applications; the Linux host manages presentation and provides a separate input path. Conversely, the Linux desktop can be presented inside an Android wallpaper or Dream service. These mechanisms are complementary examples of heterogeneous presentation, rather than evidence of one universal shared execution engine.

This is the presentation-layer counterpart to OrganicOS's heterogeneous compute and cooperative service experiments: preserve independent execution, then connect selected capabilities using an explicit interface.

## Evidence register

Inspected records include the Apollo runtime and private Onn session documentation, Moonlight wallpaper and dedicated Apollo project history, Nebula Mirror and USB capture engineering notes, installed Hyprland wallpaper configuration, capture and control scripts, current service states and mpv read-only playback properties.

No credentials, device serials, private network addresses or private screenshots are included. No source code, configuration, wallpaper selection or streaming service was changed during the inspection.

Thanks to the Sunshine, Apollo, Moonlight, scrcpy, FFmpeg, mpv, Hyprland, Omarchy and Android communities.

[Parallax Computing](PARALLAX-COMPUTING.md) · [Organic Glass](GLASS-WALLPAPER-HISTORY.md) · [Heterogeneous computing](HETEROGENEOUS-COMPUTING-HISTORY.md) · [OrganicOS home](../README.md)
