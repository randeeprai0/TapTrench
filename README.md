# TapTrench

Instantly share links and text from your phone to laptop over the same Wi-Fi network.

## Features
- **QR Code Discovery**: Scan to connect phone automatically
- **Live Updates**: See new items instantly on the laptop
- **Clipboard Integration**: Received items are auto-copied
- **History**: Last 50 items stored locally

## Setup
1. Install dependencies (one-click):
   ```cmd
   run_taptrench.bat
   ```
   This script handles pip installation, starts the server, opens the laptop UI, and displays the QR code URL.
2. Manual setup (optional):
   - Install requirements: `pip install -r requirements.txt`
   - Start server: `python server.py`
   - Run tests: `python -m pytest`
3. On your laptop, open the QR code or go to `http://localhost:8765`
4. On your phone, scan the QR code to open the sending UI

## Next Features to Add
- [ ] Browser extension for one-click sending
- [ ] File transfer support
- [ ] Multi-device sync
- [ ] Dark mode toggle
- [ ] Customizable hotkeys

## License
MIT